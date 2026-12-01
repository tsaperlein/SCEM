#!/usr/bin/env python3
"""Search the local SCEM lab questions, model answers and study guide."""

import argparse
import os
import re
import sqlite3
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GUIDE = ROOT / "docs" / "lab" / "STUDY_GUIDE.md"
WEEK = re.compile(r"Week\s+0*(\d+)\b", re.I)
EXERCISE = re.compile(r"(?:Exercise\s+|Q\s*)0*(\d+)\b", re.I)
REFERENCE = re.compile(r"\b(?:week|lab|w)\s*0*(\d+)\b", re.I)
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*$")
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
WORD = re.compile(r"[a-z0-9]+(?:[._][a-z0-9]+)*", re.I)
STOP = set("a an and are as be can could do does explain find for from get how i in is it me of on or please r s show should solution that the this to use using was were what when where which with would you".split())
ALIASES = (
    ("paired", "matched", "before after", "within instance"),
    ("bootstrap", "resampling", "with replacement"),
    ("clt", "central limit theorem"),
    ("fwer", "family wise error", "multiple comparisons", "multiplicity"),
    ("mres", "minimally relevant effect size"),
    ("rmse", "root mean squared error"),
    ("mae", "mean absolute error", "average error"),
    ("logit", "logistic", "log odds"),
    ("ppv", "positive predictive value", "positive test posterior"),
    ("generalisation", "generalization", "held out", "test set"),
    ("blocked anova", "complete blocks", "blocking"),
    ("dunnett", "all vs one", "against a reference"),
    ("tukey", "all vs all", "all pairs"),
)


@dataclass(frozen=True)
class Entry:
    week: int
    kind: str
    title: str
    topic: str
    exercise: int | None
    path: Path
    start: int
    end: int
    body: str

    @property
    def key(self):
        if self.exercise is not None:
            return f"W{self.week:02d}-Q{self.exercise:02d}"
        source = {"study guide": "G", "model answer": "M", "assignment": "A"}[self.kind]
        return f"W{self.week:02d}-{source}-{self.start}"


def sections(path):
    """Yield heading ranges while ignoring headings inside code and comments."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    starts = []
    fence = None
    comment = False
    for index, line in enumerate(lines):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            continue
        if comment:
            comment = "-->" not in line
            continue
        if line.lstrip().startswith("<!--"):
            comment = "-->" not in line
            continue
        if marker:
            fence = marker[1]
            continue
        heading = HEADING.match(line)
        if heading:
            starts.append((index, heading[2].strip("# ")))
    for position, (start, title) in enumerate(starts):
        stop = starts[position + 1][0] if position + 1 < len(starts) else len(lines)
        while stop > start + 1 and not lines[stop - 1].strip():
            stop -= 1
        yield title, start + 1, stop, "\n".join(lines[start:stop])


def source_kind(path):
    name = path.stem.lower()
    if "solution" in name or "modelanswer" in re.sub(r"[^a-z]", "", name):
        return "model answer"
    if "assignment" in name and "checkfile" not in name:
        return "assignment"
    return None


def load_entries(lab_root: Path):
    entries = []
    for path in sorted(lab_root.rglob("*.Rmd")):
        if path.name.startswith("."):
            continue
        week = WEEK.search(path.relative_to(lab_root).parts[0])
        kind = source_kind(path)
        if not week or not kind:
            continue
        topic = ""
        for title, start, end, body in sections(path):
            exercise = EXERCISE.match(title)
            if not exercise:
                if title.lower() in {"setup", "a word of advice", "important notes:"}:
                    continue
                topic = title
            if exercise or end > start:
                entries.append(Entry(int(week[1]), kind, title, topic,
                                     int(exercise[1]) if exercise else None,
                                     path, start, end, body))
    if GUIDE.exists():
        week = None
        for title, start, end, body in sections(GUIDE):
            if title == "Compact Reference":
                break
            heading_week = WEEK.match(title)
            if heading_week:
                week = int(heading_week[1])
            if week and end > start:
                entries.append(Entry(week, "study guide", title, "", None,
                                     GUIDE, start, end, body))
    return entries


def terms(query):
    return list(dict.fromkeys(word for word in WORD.findall(query.lower())
                              if word not in STOP and not word.isdigit()))


def search(entries, query, week, limit):
    # Exact IDs and week/exercise phrases can bypass text ranking.
    week_ref = REFERENCE.search(query)
    exercise_ref = re.search(r"\b(?:exercise\s+|question\s+|q\s*)0*(\d+)\b", query, re.I)
    week = week if week is not None else int(week_ref[1]) if week_ref else None
    candidates = [entry for entry in entries if week is None or entry.week == week]
    if exercise_ref:
        return [e for e in candidates if e.exercise == int(exercise_ref[1])]
    if week_ref:
        query = query[:week_ref.start()] + query[week_ref.end():]
    words = terms(query)
    if not words:
        if week is not None:
            return [entry for entry in candidates if entry.exercise][:limit]
        raise ValueError("Use a topic, R function, or a reference such as W08-Q03.")

    normalised = " ".join(words)
    expansion = []
    for group in ALIASES:
        if any(re.search(rf"\b{re.escape(alias)}\b", normalised) for alias in group):
            expansion.extend(group)
    with sqlite3.connect(":memory:") as connection:
        connection.execute("CREATE VIRTUAL TABLE lab USING fts5(title, topic, body, tokenize='unicode61 remove_diacritics 2')")
        connection.executemany("INSERT INTO lab VALUES (?, ?, ?)",
                               [(entry.title, entry.topic, entry.body) for entry in candidates])
        expression = " OR ".join(f'"{word}"' for word in dict.fromkeys(words + expansion))
        ranked = connection.execute(
            "SELECT rowid, bm25(lab, 5.0, 1.5, 1.0) FROM lab WHERE lab MATCH ?",
            (expression,),
        ).fetchall()

    def rank(hit):
        row, score = hit
        entry = candidates[row - 1]
        content = entry.body.lower()
        matches = sum(bool(re.search(rf"(?<!\w){re.escape(word)}(?!\w)", content))
                      for word in words)
        return -matches, entry.exercise is None, preferred(entry), score

    return [candidates[row - 1] for row, _ in sorted(ranked, key=rank)][:limit * 3]


def preferred(entry):
    return {"model answer": 0, "assignment": 1, "study guide": 2}[entry.kind]


def location(entry):
    path = entry.path
    if path.is_relative_to(ROOT):
        path = path.relative_to(ROOT)
    return f"{path}:{entry.start}-{entry.end}"


def print_results(found, entries, command, limit):
    by_id = defaultdict(list)
    for entry in entries:
        by_id[entry.key].append(entry)

    keys = list(dict.fromkeys(entry.key for entry in found))[:limit]
    if not keys:
        print("No matching lab entries. Try a shorter term, R function, or exercise ID.")
        return
    for key in keys:
        sources = sorted(by_id[key], key=preferred)
        answer = sources[0]
        status = answer.kind
        if answer.kind == "assignment":
            status = "assignment source (no model answer indexed for this entry)"
        print(f"{key} | {answer.title} | {status}")
        for entry in sources:
            print(f"  {entry.kind}: {location(entry)}")
            if command == "show":
                print(entry.body)
        if command == "search":
            matched = next(entry for entry in found if entry.key == key)
            excerpt = next((line.strip() for line in matched.body.splitlines()[1:]
                            if line.strip() and not line.lstrip().startswith(("`", "#", ":::",
                                                                             "<!--", "----", "****"))), "")
            if excerpt:
                print(f"  {excerpt[:180]}")
        print()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--lab-root",
        type=Path,
        default=os.environ.get("SCEM_LAB_ROOT") or ROOT / "Lab",
        help="Directory containing the Week N folders (default: SCEM_LAB_ROOT or the repository's Lab directory).",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    lookup = commands.add_parser("search", help="Find candidate questions and worked topics.")
    lookup.add_argument("query")
    lookup.add_argument("--week", type=int)
    lookup.add_argument("--limit", type=int, default=6)
    show = commands.add_parser("show", help="Print exact source excerpts for a result ID.")
    show.add_argument("id")
    listing = commands.add_parser("list", help="List exercise IDs and source files.")
    listing.add_argument("--week", type=int)
    args = parser.parse_args()
    lab_root = args.lab_root.expanduser().resolve()
    if not lab_root.is_dir():
        parser.error(f"lab directory not found: {lab_root}. Set --lab-root or SCEM_LAB_ROOT to the directory containing the Week N folders.")
    try:
        entries = load_entries(lab_root)
        if args.command == "search":
            if args.limit < 1:
                parser.error("--limit must be at least 1")
            found = search(entries, args.query, args.week, args.limit)
            print_results(found, entries, "search", args.limit)
        elif args.command == "show":
            found = [entry for entry in entries if entry.key == args.id.upper()]
            if not found:
                parser.error(f"unknown lab entry ID: {args.id}")
            print_results(found, entries, "show", 1)
        else:
            found = [entry for entry in entries if entry.exercise is not None
                     and (args.week is None or entry.week == args.week)]
            print_results(found, entries, "list", len(found))
    except (OSError, ValueError, sqlite3.OperationalError) as error:
        parser.exit(2, f"Lab search: {error}\n")


if __name__ == "__main__":
    main()
