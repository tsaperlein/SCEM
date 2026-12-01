# SCEM Coursework 2026 — Consolidated Q&A

**Unit:** EMATM0061 — Statistical Computing and Empirical Methods 2026  
**Source:** Blackboard **Coursework Q&As** discussion, supplied as `Pasted text(3).txt`  
**Organisation:** 21 discussion threads, ranked from highest practical importance to lowest. Questions and replies are paraphrased, not reproduced verbatim.  
**Statuses:** **Answered** = an instructor/staff member replied; **Pending** = no answer appears in the supplied extract; **Referred to instructions** = instructor directed students to other official documents rather than answering directly.

> **Scope:** This document summarises the Q&A as supplied. Where a point is clarified using the separate *Coursework General Instructions*, it is explicitly labelled **General Instructions cross-reference**. A question without an instructor reply is not presented as answered. New announcements or replies made after this extract may supersede it.

## Read these first — the most important points

1. **Task 3 Q1(e) correction:** use the number of datasets **`N` calculated in part (c)** in `get_cw_datasets()`, **not `N_test`** (the Task 1 test-set size). Felipe confirmed the original wording was wrong.
2. **AI is tightly restricted.** Felipe allowed a free LLM to check **“Have I answered all elements of this question?”** when phrased that way, and explicitly allowed locally run LLMs. This does **not** permit AI to write answers, design experiments, or interpret results. **General Instructions cross-reference:** paid/subscription AI tools are prohibited for coursework-related activities, and AI use must be acknowledged.
3. **The exact list of permitted free AI models remains unanswered in this extract.** A student asked about free models offered through OpenCode, but no instructor response appears.
4. **Submit one ZIP containing three separate task sets**, not a single combined report: each task needs its `.Rmd`, its knitted `.pdf`, and its automatically generated `_sessionInfo.rds` file. **General Instructions cross-reference:** nine files in total.
5. **Official deadline:** Tuesday **1 December 2026**; Felipe recommends completing/submitting by **Friday 27 November**. **General Instructions cross-reference:** exact deadline **13:00 Bristol/UK time**. Late penalties may be applied automatically, and Felipe cannot waive them.
6. **Each PDF must make sense on its own** as a short technical report. Include concise context, what you did, and the result, even for questions without explicit explanation marks. Generally hide R code with `echo=FALSE`.
7. **Do not alter margins, font sizes, or line spacing** to meet the PDF page limit. **General Instructions cross-reference:** Task 1 = 2 pages, Task 2 = 2 pages, Task 3 = 3 pages; exceeding a limit incurs a five-mark penalty for that task.
8. **Task 3 model tuning is not marked.** The focus is the validity of the statistical comparison, not maximising raw model performance.
9. **Task 2 baseline-model wording is intentional.** Follow the specified `model_bl` approach, even if it gives a slightly different threshold from Task 1.
10. **Do not overcomplicate the work.** Techniques outside the syllabus do not automatically earn extra marks; focus on the published criteria.

---

## Priority A — Corrections, compliance, deadlines and marking risks

### 1. Task 3 Q1(e): Should `get_cw_datasets()` use `N_test` or `N`?
**Asked:** James Restell, 16 Nov 2026 · **Answered:** Felipe Campelo, 18 Nov 2026  
**Answer:** The instruction saying `N = N_test` in part (e) is an error. Use **`N` from Task 3 part (c)**, the calculated number of datasets. `N_test` refers to a different quantity from Task 1. Felipe said he would circulate an announcement.  
**Why this matters:** It directly affects the quantity of generated datasets and subsequent analysis.

### 2. Can a free LLM check whether all question elements were answered? Are local LLMs allowed?
**Asked:** Anonymous, 3 Nov 2026 · **Answered:** Felipe Campelo, 3 Nov 2026  
**Answer:** **Yes** to asking a free LLM **“Have I answered all elements of this question?”**, specifically **if phrased like that**. **Yes** to locally run LLMs; Felipe said he would prefer that approach.  
**Boundary:** This is permission for the narrowly stated check, **not** for AI-generated answers, experiment design, or result analysis. **General Instructions cross-reference:** allowed uses are selective; paid/subscription AI is disallowed, and AI support must be declared.

### 3. Which exact free AI models are permitted, including free models available via OpenCode?
**Asked:** Christopher Soo, displayed as “12 hours ago” in supplied extract · **Status: PENDING**  
**Question:** Whether free model access (for example through OpenCode) is acceptable even when comparable models are paid elsewhere; requests a precise permitted-model list.  
**Answer:** **No instructor response appears in the supplied Q&A.** Do not infer that a particular model or service is approved merely because its usage is labelled free.  
**Next action:** Check Blackboard for a newer reply or ask Felipe for a model-specific clarification before relying on it.

### 4. What exactly must be submitted?
**Posted as FAQ:** Felipe Campelo, 13 Oct 2026 · **Status: Answered**  
**Answer:** For **each** of the three tasks submit: the source **`.Rmd`**, the knitted **PDF (not HTML)**, and a generated **RDS** file.  
**General Instructions cross-reference:** the final ZIP should contain `Task1.Rmd`, `Task1.pdf`, `Task1_sessionInfo.rds`, the corresponding three `Task2` files, and the corresponding three `Task3` files.  
**Practical importance:** Don't mistakenly submit only the PDF or a combined report.

### 5. What is the deadline, and how strict is late submission?
**Posted as FAQ:** Felipe Campelo, 13 Oct 2026 · **Status: Answered**  
**Answer:** **1 December 2026** is the final deadline. Felipe strongly advises finishing and submitting by **27 November**. Even being a few minutes late may incur a penalty; lateness penalties are handled automatically by the school office and are outside Felipe's power to waive.  
**General Instructions cross-reference:** **13:00, Bristol time**, on 1 December 2026.

### 6. Should the PDF include code, printed output, and explanations for each question?
**Asked:** Anonymous, 9 Nov 2026 · **Answered:** Felipe Campelo, 12 Nov 2026  
**Answer:** The knitted PDF should be a **standalone short technical report** understandable to a colleague or stakeholder. In most cases set **`echo=FALSE`** so readers do not see code. Do **not** leave sections blank just because a question primarily asks you to create a variable. Instead provide a **brief explanation** of what was done and what the result shows; print statements are not inherently necessary. Use the template's pre-written introduction as a guide.  
**Why this matters:** An Rmd can contain correct computations but still produce an inadequate report.

### 7. Are explanations necessary even when only the conclusion receives explicit marks?
**Asked:** Anonymous, 20 Nov 2026 · **Answered:** Felipe Campelo, 22 Nov 2026  
**Answer:** **Yes, provide sufficient explanation.** The PDF must stand alone as a short technical summary. For each question, the recommended pattern is: **what needed to be done → what was done → what the results were**. See the dummy task and example solution on Blackboard to judge the expected level of detail.  
**Why this matters:** Do not interpret a zero in a specific explanation-mark column as permission to omit all context.

### 8. Task 2 Q1(c): Should the baseline tuning curve use `model_bl` or `model_tuning` from Task 1?
**Asked:** Anonymous, 9 Nov 2026 · **Answered:** Felipe Campelo, 12 Nov 2026  
**Answer:** **Follow the Task 2 specifications and use the stated baseline model (`model_bl`).** Task 2 Q1 is finding an optimal threshold for each model independently; it is **not yet** directly comparing `model_bl` and `model_us_tuning`. The later test-set comparison is between `model_bl` and `model_us` fitted on the full training data. A small difference from the Task 1 threshold is expected and not a major concern.  
**Optional observation:** Felipe says a short, relevant explanation comparing thresholds may demonstrate methodological thoroughness; this is **not** a requirement to add a large extra analysis.

### 9. Can font size, line spacing, margins or headings be changed to fit the page limit?
**Asked:** Ihraz Fahmid Bhuiyan (15 Nov) and Anonymous (16 Nov) · **Answered:** Felipe Campelo, 16 Nov 2026  
**Answer:** **No** to shrinking title sizes, line spacing, margins, or similar layout settings to fit more content. **Yes** to using Markdown heading levels such as `#` and `##`, although Felipe notes that keeping task headers at `##` and using `###` for subheadings also works. The limit applies to the **knitted PDF**.  
**General Instructions cross-reference:** the limits are **2 pages for Tasks 1 and 2; 3 pages for Task 3**. Felipe's short reply affirming a student's “2-page limit” wording should not be taken to override Task 3's explicit 3-page limit.

### 10. Can graph sizes be reduced with `fig.width` and `fig.height`?
**Asked:** Anonymous, 22 Nov 2026 · **Status: PENDING in the supplied Q&A**  
**Question:** Whether figures may be made smaller using chunk dimensions, provided they remain legible.  
**Q&A answer:** **No instructor response appears in the supplied extract.**  
**General Instructions cross-reference:** Felipe's existing general guide **explicitly recommends** adjusting figure dimensions with chunk options to help stay inside the limit, **provided figures remain readable**. This is distinct from changing document margins/font sizes.

### 11. Will Task 3 lose marks if Random Forest/tree models are not heavily tuned?
**Asked:** Anonymous, 21 Nov 2026 · **Answered:** Felipe Campelo, 22 Nov 2026  
**Answer:** **Hyperparameter tuning of the additional Task 3 models is not part of the marking.** The focus is the **statistical comparison methodology**, not obtaining the best possible model performance. Distinguish a model that truly fails to run from one that runs but gives unimpressive results; Felipe's reassurance specifically addresses the latter.  
**Time-saving implication:** Don't spend disproportionate time chasing marginal model-performance improvements.

## Priority B — Implementation, scope, and report production

### 12. Can packages such as `ggplot2` be installed?
**Asked:** Anonymous, 12 Nov 2026 · **Answered:** Felipe Campelo, 13 Nov 2026  
**Answer:** **Yes**, install packages on your own machine as needed. You may load them in coursework code with `library(...)`. What is prohibited is including **`install.packages()`** or equivalent installation calls **inside the submitted Rmd**.  
**Why this matters:** “Don't include installation code in the submission” does **not** mean “never install any package locally.”

### 13. Do more advanced techniques beyond the syllabus earn extra marks?
**Asked:** Christopher Soo, 19 Oct 2026 · **Answered:** Sarah Sachs, 20 Oct; Felipe Campelo, 21 Oct  
**Answer:** **Not automatically.** Marks follow the published marking criteria, so advanced modelling, extra diagnostic tests and additional metrics do not independently earn extra credit. Extensions are welcome where they genuinely support the assigned analysis. Felipe adds that questions inviting advanced or creative approaches will say so explicitly.  
**Priority:** Complete the required method and explanation first.

### 14. Must statistical formulas be included in explanations?
**Asked:** Ranjeev Arul David, 16 Nov 2026 · **Answered:** Felipe Campelo, 16 Nov 2026  
**Answer:** Include a formula **when it helps or is necessary**; otherwise omit it. **Context matters more than displaying formulas.** You can cite an appropriate formula in Montgomery's book instead of writing it out in full.

### 15. Can the final report be authored separately in LaTeX?
**Asked:** Walid El Halla, 21 Oct 2026 · **Answered:** Felipe Campelo, 21 Oct 2026  
**Answer:** The required PDF should be **generated by knitting the supplied Rmd**. LaTeX syntax **can be used inside the Rmd** and will be processed during PDF generation. Felipe did not endorse replacing the provided Rmd-to-PDF workflow with a completely separate report.

### 16. How are marks allocated? Is a detailed rubric available?
**Asked:** Shuming Zhao, 13 Oct 2026 · **Answered:** Sarah Sachs and Felipe Campelo, 14 Oct 2026  
**Answer:** **Task 1: 25 marks; Task 2: 30 marks; Task 3: 45 marks.** Each task has finer percentages for its individual items; these percentages must be converted into marks using that task's total. Felipe said he would release a marking spreadsheet alongside each task descriptor.  
**Practical point:** Use the task-specific marking breakdown rather than assuming equal marks for all questions.

### 17. Should all tasks be one report, and can AI help understand question wording?
**Asked:** Anonymous, 9 Nov 2026 · **Status: REFERRED TO INSTRUCTIONS**, Felipe Campelo, 9 Nov 2026  
**Answer on submission format:** Felipe points to the **Coursework Submission Instructions**, rather than repeating the requirements. **Cross-reference:** submit separate Task 1/2/3 files packaged into **one ZIP**, not a single combined PDF.  
**Answer on AI interpreting/breaking down questions:** Felipe refers the student to **page 2 of the Coursework General Instructions**, **without giving a separate yes/no**. Do not treat this reply as blanket permission to have AI interpret the assignment or determine your solution. Follow the explicitly permitted uses in that document.

## Priority C — General course information and logistics

### 18. Are handwritten or manual calculations required?
**Posted as FAQ:** Felipe Campelo, 13 Oct 2026 · **Status: Answered**  
**Answer:** **No**. The coursework is completed **100% in R**, using the supplied R Markdown templates.

### 19. When are tasks released, are there weekly submissions, and when is lab support?
**Posted as FAQ:** Felipe Campelo, 13 Oct 2026 · **Status: Answered**  
**Answer:**

| Task | Release | Lab support mentioned |
|---|---|---|
| Task 1 | 2 Nov 2026 | 6 Nov |
| Task 2 | 9 Nov 2026 | 13 Nov |
| Task 3 | 16 Nov 2026 | 20 and 27 Nov |

There are **no weekly submissions**. All three tasks are submitted together at the end. The earlier general-description document explained structure and rules, not the actual task details.

### 20. What format and difficulty progression should be expected?
**Posted as FAQ:** Felipe Campelo, 13 Oct 2026 · **Status: Answered**  
**Answer:** Three tasks of **increasing complexity**, each supplied as an **R Markdown file** containing both the instructions and space for solutions, like the regular labs.

### 21. Is there an exam or test?
**Posted as FAQ:** Felipe Campelo, 13 Oct 2026 · **Status: Answered**  
**Answer:** **No exam.** The unit is assessed **100% through final coursework**.

---

## Open questions to watch

- **Exact permitted free AI models / OpenCode access:** no reply shown to Christopher Soo's question. This may need a current Blackboard check or a new clarification from Felipe.
- **Figure-size follow-up:** no direct reply appears to the 22 Nov question, although the already-published General Instructions permit resizing figures provided they remain readable.

## How to use this reference

- Before **Task 2**, revisit **#8**.
- Before **Task 3**, revisit **#1** and **#11**.
- Before generating final PDFs, revisit **#6–7, #9–10, #14–15**.
- Before using AI, revisit **#2–3 and #17**, then consult the *original* General Instructions.
- Before submission, revisit **#4–5 and #12** and the separate *Coursework Submission Instructions*.

**Source integrity:** This file is a prioritised digest of the supplied discussion, not a replacement for the official task Rmd files or lecturer announcements. If a newer official announcement changes a requirement, follow the newer official instruction.
