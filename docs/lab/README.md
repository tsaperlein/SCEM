# SCEM lab question and solution library

Read the [SCEM Lab Study Guide](STUDY_GUIDE.md) for weekly concepts, R functions and worked approaches. To find the original questions and implementations, open the SCEM repository as your Codex workspace and ask in plain language.

- “Find the lab solution for a paired t-test on repeated algorithm runs. Explain how it matches the instances.”
- “Find the Week 8 A/B test and show how to apply Holm’s correction.”
- “Show me Lab 9 Question 2 and explain the blocked ANOVA formula.”
- “Where do the labs use `map_dbl()` to simulate a sampling distribution?”

Codex uses the [lab lookup workflow](AGENT_WORKFLOW.md) to search the lab sources, open the best match, and cite the question and implementation. Search covers headings, prompts, explanations, and R code. It also includes study-guide topics for interpretation and corrections. Week 9 currently has assignment material and worked examples.

## Get a roadmap for a whole question

In Codex, type **Lab-only roadmap** and paste the full question, or attach the question file to the same message. Codex breaks it down, checks which steps the labs demonstrate, and points you to the relevant exercises, R functions and source lines. See the [lab-only roadmap workflow](AGENT_WORKFLOW.md#lab-only-roadmap).

## Search setup

The original questions and answers live in the separate course `Lab` directory. On the machine with the original OneDrive folder, run this from the repository root.

```sh
export SCEM_LAB_ROOT="$HOME/Library/CloudStorage/OneDrive-UniversityofBristol/Desktop/1. SCEM/Lab"
```

On another machine, set `SCEM_LAB_ROOT` to the directory containing the `Week N` folders. For a single invocation, pass `--lab-root "/path/to/Lab"` before the subcommand. With neither set, the script looks for `Lab/` at the repository root.

```sh
python3 scripts/lab/lab_search.py search "paired t-test repeated algorithm runs"
python3 scripts/lab/lab_search.py search "Holm p.adjust" --week 8
python3 scripts/lab/lab_search.py show W08-Q03
python3 scripts/lab/lab_search.py list --week 9
```

Each hit shows an ID, source type and source line range. Exercise IDs such as `W08-Q03` group the model answer and assignment. If the exercise has multiple numbered parts, use its text or R chunk names to locate the part you want. Topic IDs point to a section of a specific source.

The command uses Python 3.10+ and its built-in SQLite module with FTS5. It creates a fresh in-memory index each run. Add new lab R Markdown files under `Week N/` in the configured lab directory and include `Assignment`, `Solutions` or `ModelAnswers` in the filename. Use headings such as `### Exercise 1` or `### Q1` for named exercises. The index picks up those files on the next search. R Markdown is the source for searchable question and answer code. Rendered HTML copies, PDFs, datasets and checker scripts stay outside the index.
