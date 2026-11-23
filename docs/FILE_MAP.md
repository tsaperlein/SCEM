# Original file map

The complete source bundle was located in `~/Desktop/scem`. The repository was created under the supplied SCEM workspace using copies. The source bundle still contains the originals. PDFs, datasets and example files were copied byte for byte.

| Original | Repository path | Change |
| --- | --- | --- |
| `.Rhistory` | Excluded | Local R history retained in the source bundle. |
| `.DS_Store` | Excluded | Finder metadata retained in the source bundle. |
| `1.pdf` | `docs/updated-checks/task1-check-update.pdf` | Lecturer's Task I check-block replacement. |
| `2.pdf` | `docs/updated-checks/task2-check-update.pdf` | Lecturer's Task II check-block replacement. |
| `3.pdf` | `docs/updated-checks/task3-check-update.pdf` | Lecturer's Task III check-block replacement. |
| `Example - Solution.pdf` | `examples/example-solution.pdf` | Rendered worked example. |
| `Example - Solution.Rmd` | `examples/example-solution.Rmd` | Worked example source. |
| `Example.Rmd` | `examples/example-task.Rmd` | Practice template. |
| `Instructions.pdf` | `docs/general-instructions.pdf` | General coursework instructions, including the deadline and page limits. |
| `maindata.rds` | `coursework/maindata.rds` | Task 3 input data. |
| `Submission.pdf` | `docs/submission-instructions.pdf` | Submission instructions listing the nine required files. |
| `Task1_data.rds` | `coursework/Task1_data.rds` | Task 1 input data. |
| `Task01.Rmd` | `coursework/Task1.Rmd` | Final `CheckAndSave` updated from `1.pdf`. |
| `Task02.Rmd` | `coursework/Task2.Rmd` | Final `CheckAndSave` updated from `2.pdf`. |
| `Task03.Rmd` | `coursework/Task3.Rmd` | Final `CheckAndSave` updated from `3.pdf`. |

## Lecturer check-block updates

The resulting chunks match the supplied PDFs after accounting for line wrapping and indentation. All bytes outside the chunks, including the original line endings, instructions and student placeholders, were preserved.

- Tasks 1–3 use the lecturer's corrected `character` type label for `MY_NAME` and reference `mismatch[i]` in the mismatch diagnostic.
- Task 2 also uses index 21 for `pval_2prop`, preserving index 20 for `ci_us_vs_bl`.
- **Manual review** — The Task 2 update still checks `model_us_tuning` at both indices 12 and 17, although Question 1(e) names the refitted model `model_us`. The published entries were copied as supplied. Check Blackboard or ask the lecturer if a later correction exists.

## Paths and dependencies

- Task 1 reads `./Task1_data.rds` and writes `Task1_sessionInfo.rds`. Both paths resolve from the template directory.
- Task 2 uses Task 1's session file. Its instructions still call the downloaded Task 1 template `Task01.Rmd`. The repository uses the required submission name `Task1.Rmd`. The Task 2 output is `Task2_sessionInfo.rds`.
- Task 3 uses `maindata.rds` and the Task 1 test-set size, either retrieved from `Task1_sessionInfo.rds` or entered as allowed by the template. It builds on the earlier tasks and has no documented file dependency on the Task 2 session output. The Task 3 output is `Task3_sessionInfo.rds`.
- The supplied examples use their own inline data or generate their data in the document. The worked solution loads `ggplot2`.
- `SCEMChecker` was absent from the local R environment at setup. The Task 3 template requires version `0.0.0.9022` or later and leaves the choice of other analysis packages to the student.
- The supplied submission PDF ends at the heading for creating the ZIP. The general instructions confirm the single-ZIP Blackboard submission.
