# EMATM0061 Statistical Computing and Empirical Methods

University of Bristol, 2026. This repository brings together the three coursework templates, supplied datasets, lecturer instructions and worked example. The coursework is individually assessed and must be completed independently.

- **Deadline** — Tuesday, 1 December 2026 at 13:00 UK time.
- **Recommended completion date** — Friday, 27 November 2026.

## Folders

- `coursework/` contains all three R Markdown templates and both input datasets. Work and knit here so that relative paths resolve.
- `docs/` contains the lecturer instructions, check-block updates, [submission checklist](docs/SUBMISSION_CHECKLIST.md) and [file map](docs/FILE_MAP.md).
- [Lab study resources](docs/lab/README.md) include the study guide and instructions for using `scripts/lab/` to find questions and worked solutions.
- `examples/` contains the practice task and its worked solution in R Markdown and PDF.
- `submission/` is a staging folder for the final nine files.

## Open and start Task 1 in RStudio

1. Open RStudio. Use **File → Open File** to open `coursework/Task1.Rmd` from this repository.
2. For interactive chunk execution, choose **Session → Set Working Directory → To Source File Location**. Check that `getwd()` ends in `SCEM/coursework`. For knitting, use **Knit Directory → Document Directory** in the Knit settings if a different directory is selected.
3. Read the instructions in the Rmd comments. Fill in your name, email and student ID in the existing header and ID placeholders. Run the **ID**, **Setup** and **loaddata** chunks in order to get started.
4. Keep the supplied datasets in `coursework/`. The Task 1 **loaddata** chunk reads `./Task1_data.rds`. To load either supplied file from the R console while in this directory, use `readRDS("Task1_data.rds")` or `readRDS("maindata.rds")`.

## Knit the completed tasks

Use R with `knitr` and `rmarkdown`, Pandoc, and a working LaTeX installation. The worked example also loads `ggplot2`. Task 3 requires `SCEMChecker` version `0.0.0.9022` or later and the packages you select under its instructions. Follow the lecturer's package setup instructions in the RStudio console. Keep package installation calls out of the submitted Rmd code.

Open each completed Rmd in RStudio and choose **Knit → Knit to PDF**. The template is configured for PDF and its final chunk produces the matching `_sessionInfo.rds`. Knit Task 1 before Task 2. Task 2 reads the Task 1 session file, and Task 3 uses Task 1's test-set size and the supplied `maindata.rds`. Keep `Task1_sessionInfo.rds` beside the templates while working on later tasks.

## Submit one ZIP on Blackboard

| Task | R Markdown | PDF | Session file | Maximum PDF pages |
| --- | --- | --- | --- | --- |
| 1 | `Task1.Rmd` | `Task1.pdf` | `Task1_sessionInfo.rds` | 2 |
| 2 | `Task2.Rmd` | `Task2.pdf` | `Task2_sessionInfo.rds` | 2 |
| 3 | `Task3.Rmd` | `Task3.pdf` | `Task3_sessionInfo.rds` | 3 |

After your final edits, regenerate each PDF and session file and copy the nine files to `submission/`. Check the PDF page limits and confirm code is hidden. ZIP only the nine files and upload the ZIP to the Blackboard submission point. Review the [general instructions](docs/general-instructions.pdf) and [submission instructions](docs/submission-instructions.pdf).
