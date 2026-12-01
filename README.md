# SCEM coursework in R

This project documents a three-part statistical computing study from the University of Bristol’s 2026 Statistical Computing and Empirical Methods module (EMATM0061). It uses R Markdown to compare approaches to class imbalance in linear B-cell epitope classification.

| Task | What it covers |
| --- | --- |
| 1 | Fit a logistic regression baseline, tune its classification threshold, and estimate balanced accuracy on held-out data. |
| 2 | Use random undersampling and compare its test-set performance with the baseline. |
| 3 | Compare four random forest training strategies across several datasets using blocked ANOVA and Tukey-adjusted pairwise comparisons. |

## Study resources

- [Lab study guide](docs/lab/STUDY_GUIDE.md) summarises statistical methods and R implementations covered in the labs.
- [Lab search setup](docs/lab/README.md#search-setup) explains how readers with access to the original lab material can search their local copies.

## Tools

The project uses R Markdown for reproducible analysis and reporting. The final experiment uses `ranger` for random forests, `ROSE` for synthetic rebalancing, and `SCEMChecker` for course dataset generation.
