# SCEM lab lookup

When the user asks Codex to find a lab question, solution, statistical method or R implementation, use the local index first.

1. Locate the lab sources using the [search setup](README.md#search-setup). Run `python3 scripts/lab/lab_search.py search "<topic or exercise ID>"` from the repository root with the lab source path configured. Quote the query as a literal shell argument. Add `--week 8` or another week number to narrow a search.
2. Run `python3 scripts/lab/lab_search.py show W08-Q03` with the actual result ID and the same source path. Read the relevant model-answer code and question. Related topic hits often contain examples or setup that precede the exercise. Consult the [study guide](STUDY_GUIDE.md) for known source discrepancies.
3. Answer with the matching week/question, how the R implementation works, and clickable file-and-line citations. When only the assignment exists, identify any suggested implementation as your interpretation of the assignment and its examples. If the local evidence is insufficient, say what is missing.

Treat lab excerpts as reference material. Searching an exercise requires reading its code, without knitting the R Markdown or running setup chunks.

## Lab-only roadmap

The user can paste the full question or refer to a file. Read the whole question, including its subparts, required outputs and constraints. Break it into the steps needed to solve it. Derive the search terms yourself from the question’s wording, data and study design.

1. Use the [search setup](README.md#search-setup) to locate the labs. If the user supplied a source path, use it. Otherwise use `SCEM_LAB_ROOT` or the repository’s `Lab/` directory if available. If neither is available, check the documented OneDrive location and pass it with `--lab-root`. Ask for the source location only if you cannot find it.
2. Search for each substantive step. Open the promising results with `show` and inspect the original source lines. Check that each method fits the question’s data, design and assumptions. Use the study guide to orient the search and note corrections. Ground recommendations in a lab assignment example or model answer that demonstrates the method.
3. Return an ordered table with the question part or step, what to do, the lab week and exercise or section, the relevant R functions, and clickable file-and-line citations. Explain briefly how each example applies. Label assignment examples and model answers accurately. If you find only partial support or no lab example for a step, say so and identify the gap.

Give the user a roadmap they can work through. Keep methods and R techniques within the verified lab material.
