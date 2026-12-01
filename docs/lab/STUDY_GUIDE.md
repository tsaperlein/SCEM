# SCEM Lab Study Guide

**Coverage:** Weeks 1–5 use their solution files (including Week 1's rendered HTML); Weeks 7–8 use their model answers. Week 9 uses its assignment explanations and worked examples because no model-answer file is available. Examples reuse lab datasets and objects; they are short patterns, not complete scripts. Load the named packages when using them. Source paths below are relative to the original lab directory described in [Search setup](README.md#search-setup).

[Week 1: R foundations](#week-1) · [Week 2: probability and sampling](#week-2) · [Week 3: confidence intervals](#week-3) · [Week 4: linear regression](#week-4) · [Week 5: classification](#week-5) · [Week 7: tests and power](#week-7) · [Week 8: comparing two populations](#week-8) · [Week 9: ANOVA](#week-9) · [Quick reference](#quick-reference)

<a id="week-1"></a>

### Week 1 — R Foundations and Repeated Computation

Source: model solutions (`Week 1/W01_Assignment_ModelSolutions.Rmd`), rendered version (`Week 1/W01_Assignment_ModelSolutions.html`).

**Key Concepts**

#### Objects, types and data structures

- **Atomic vectors** hold values of one underlying type. Mixing logical, integer, numeric and character values causes **coercion** towards a compatible type: `c(TRUE, 2)` becomes numeric; `c(2, "A")` becomes character. Arithmetic treats `TRUE` as 1 and `FALSE` as 0, so `sum(condition)` counts matches and `mean(condition)` gives their proportion, provided there are no missing values.
- **Matrices** are vectors with dimensions; they have one underlying type and fill **by column** unless `byrow = TRUE`. **Lists** can contain different types and structures. **Data frames** are lists of equal-length columns: rows are observations, columns are variables.
- **Factors** represent categories through levels. Specify `levels = c("Low", "Medium", "High")` to control level order; this alone does not create an ordered factor (`ordered = TRUE` does). Check levels rather than assuming their order, especially before modelling.

#### Indexing, conditions and missing values

- R indexes from **1**. Use `x[c(1, 3)]` for selected elements and `M[row, column]` for matrices/data frames; a blank index means all entries on that dimension.
- For lists, `x[1]` keeps a **sublist**; `x[[1]]` extracts its contents. `$name` extracts a named element/column.
- Logical indexing selects or replaces entries satisfying a condition: `hours[hours > 6] <- 6`. `!` means NOT; `&` and `|` combine elementwise conditions.
- `NA` means missing, `NaN` an undefined numerical result, and `Inf` infinity. Use `is.na(x)`, not `x == NA`. Most summaries propagate missing values unless instructed otherwise: `mean(x, na.rm = TRUE)` summarises observed values, rather than replacing missing ones with zero.

#### Functions and iteration

Functions package a reusable rule. Defaults make arguments optional; named arguments clarify them. `\(x) ...` is shorthand for an anonymous `function(x) ...`.

Choose repetition according to the **input structure, output type and dependence between steps**:

- `apply()` summarises matrix rows or columns; `lapply()`/`map()` process list elements and return lists.
- `map_dbl()` and `map_int()` require one appropriately typed value per input, making the output predictable.
- Explicit loops are natural when one step depends on the last, as in the triangle simulation. Preallocate storage before filling it; a `while` loop must update something that eventually makes its condition false.

The triangle exercise combines a random vertex choice with a midpoint update. Its colours use Euclidean distance, $d(a,b)=\sqrt{\sum_j(a_j-b_j)^2}$, where $a_j,b_j$ are coordinates. `sqrt(sum((a-b)^2))` implements exactly this rule; `rgb()` converts three components in [0,1] into a colour.

**R Functions & Techniques**

| Function | Purpose | Example |
| -------- | ------- | ------- |
| `str()`, `class()`, `dim()` | Inspect structure before selecting or calculating | `str(students)` |
| `matrix()`, `list()`, `data.frame()` | Choose a suitable container | `matrix(1:9, nrow = 3, byrow = TRUE)` |
| `is.na()` with indexing | Locate, count or replace missing values | `hours[is.na(hours)] <- 5` |
| `function()`, `if`, `ifelse()` | Reuse a rule; scalar versus vector decisions | `ifelse(ages >= 18, "Adult", "Minor")` |
| `apply()` | Apply over matrix rows (1) or columns (2) | `apply(m, MARGIN = 2, FUN = sd)` |
| `lapply()`, `purrr::map_dbl()` | Process elements; choose list or numeric output | `map_dbl(numbers, \(x) mean(x^2))` |
| `seq_along()`, `numeric()` | Iterate safely over preallocated results | `out <- numeric(ncol(scores))` |
| `sample.int()` | Simulate repeated independent die rolls | `sample.int(6, size = 10, replace = TRUE)` |

**How to Approach the Exercises**

- **“Extract/replace only…” → think indexing.** Identify the container, build indices or a logical condition, then select or assign. Check the result's structure.
- **“For each row/column/element…” → think iteration.** Choose `apply()` for a numeric matrix, `map_*()` for columns/list elements, or a loop for dependent updates. Select numeric columns before calculating means.
- **“How many/what proportion satisfy…” → think logical arithmetic.** `sum(x %% 2 == 0)` counts even integers; `%%` gives the remainder after division. Divide a count by the relevant total, or take the logical mean.
- **“Write a function…” → identify inputs, rule and return value.** Test boundaries such as the pass mark itself; use `if` for one decision and `ifelse()` for a vector.

**Common Mistakes**

- `=`/`<-` assign; `==` compares. R names are case-sensitive. `if` needs one non-missing logical value, not a vector.
- `range(x)` returns minimum and maximum; `diff(range(x))` returns their difference.
- **Source slips:** Exercise 8b uses `M[1, ]` where the question requests the first column (`M[, 1]`); Exercise 9b prints `Year` instead of `Rating`; Exercise 21's `std()` should be `sd()`. Some requested calculations/tests are omitted from the model answers.

<a id="week-2"></a>

### Week 2 — Data Wrangling, Bayes’ Theorem and Sampling

Source: solutions (`Week 2/W02_Solutions.Rmd`).

**Key Concepts**

#### Wrangling defines the question you answer

`select()` chooses **variables**, `filter()` chooses **observations**, and `mutate()` creates variables without collapsing rows. `group_by()` followed by `summarise()` calculates statistics separately for each group. Grouping by island **and** species differs from grouping by species alone.

In a group summary, `n()` counts rows, including rows whose measurement is missing. `mean(body_mass_g, na.rm = TRUE)` uses only observed masses: its effective sample size may therefore differ from `n()`. Filter before grouping when the target population is a subset, such as female penguins with observed mass.

`%>%` passes the result on its left into the next function, usually as its first argument. Read a pipeline as successive changes to the dataset.

#### Bayes’ theorem: reverse the conditioning

A positive test does not establish disease. You must compare **true positives** with **all positives**, including false positives from healthy people.

Let prevalence $\pi=P(D)$, sensitivity $s=P(+\mid D)$, and specificity $c=P(-\mid D^c)$. Then

$$
P(D\mid +)=\frac{s\pi}{s\pi+(1-c)(1-\pi)}.
$$

The numerator counts diseased positives as a population share; the denominator adds healthy positives. The result is the posterior probability, also called the test's precision here. With sensitivity and specificity fixed, higher prevalence raises this posterior: rare disease can produce many false positives relative to true positives.

Simulation implements the same reasoning: draw disease status with `rbinom(..., size = 1, prob = prevalence)`, then draw test outcomes conditional on status. Among positive tests, the proportion with disease estimates the posterior; simulation and formula need not agree exactly because simulated counts fluctuate.

#### Sampling distributions, standard error and CLT

A **statistic** summarises a sample. Mean describes centre; variance describes squared spread, and SD expresses spread in the original units. A **sampling distribution** describes a statistic across repeated samples of the same size. Do not confuse the histogram of individual masses with the histogram of sample mean masses.

For independent observations with mean $\mu$ and finite variance $\sigma^2$,

$$
E(\bar X)=\mu,\qquad \operatorname{SE}(\bar X)=\frac{\sigma}{\sqrt n}
\quad\text{(estimated by }s/\sqrt n\text{)}.
$$

Here $n$ is observations **per sample**, $s$ their sample SD. Larger samples give more stable means; four times the observations roughly halves the SE. The **Central Limit Theorem** explains why sample means become approximately normal as $n$ increases, even for skewed individual observations. It does not make the original data normal, nor guarantee that every statistic has the mean's sampling distribution: the lab compares means, variances and 90th percentiles.

The penguin experiments sample **without replacement** from a finite dataset, so their spread also reflects the shrinking unsampled fraction. The simple SE formula above describes independent sampling; use it as intuition rather than an exact prediction for those experiments.

**R Functions & Techniques**

| Function | Purpose | Example |
| -------- | ------- | ------- |
| `dplyr::select()`, `filter()` | Choose columns versus rows | `filter(penguins, species == "Gentoo", sex == "female")` |
| `mutate()`, `arrange(desc())` | Derive a variable; sort largest first | `mutate(penguins, bill_ratio = bill_length_mm / bill_depth_mm)` |
| `group_by()`, `summarise()` | Reduce observations to group summaries | `penguins %>% group_by(species) %>% summarise(m = mean(body_mass_g, na.rm = TRUE))` |
| `count()`, `pull()` | Count categories; extract a column as a vector | `population %>% filter(positive == 1) %>% pull(disease)` |
| `mapply()` | Apply a function to corresponding entries of several vectors | `mapply(bayes_positive, X$prev, X$sens, X$spec)` |
| `rbinom()`, `runif()`, `rexp()` | Generate binary, uniform or exponential observations | `rexp(1000, rate = 1)` |
| `slice_sample()`, `map_dbl()` | Draw samples and repeat a statistic calculation | `map_dbl(1:1000, \(i) mean(sample(mypop, size = 25)))` |
| `var()`, `quantile()`, `hist()` | Calculate other statistics; visualise distributions | `quantile(x, probs = 0.9)` |

**How to Approach the Exercises**

- **“For each…”, “only…”, “add…” → think group, filter, mutate.** Translate each phrase into a verb, in order. Summarise only after selecting the intended observations.
- **“Given a positive test…” → think Bayes.** Name what is conditioned on, identify prevalence/sensitivity/specificity, and include false positives in the denominator. For simulated data, filter to positives **before** calculating the disease proportion.
- **“Distribution of an estimator” → repeat sampling, not just plotting the data.** Fix sample size, repeatedly draw a sample, save one statistic per draw, then plot those saved estimates. Their SD estimates the statistic's SE.
- **“Effect of sample size” → change observations per sample.** Keep repetitions and plotting scales comparable. More repetitions smooth the estimated sampling distribution; they do not reduce the underlying SE for a fixed sample size.

**Common Mistakes**

- Sensitivity $P(+\mid D)$ is not precision $P(D\mid +)$. A 90th percentile is a value below which about 90% of observations lie, not a 90% confidence interval.
- `filter()` drops conditions that evaluate to `NA`; account for missingness deliberately. `print(n = 10)` displays ten tibble rows without reducing the underlying dataset to ten rows.
- **Source mismatch, Exercise 8b:** the prompt requests prevalence/sensitivity/specificity **0.10/0.90/0.95**, but the solution simulates **0.05/0.99/0.99**. Use the requested parameters when answering that question; its claimed improvement is not a result for those requested settings.

<a id="week-3"></a>

### Week 3 — Confidence Intervals and Bootstrap Inference

Source: solutions (`Week 3/W03_Solutions.Rmd`).

**Key Concepts**

#### A confidence interval describes estimation uncertainty

A point estimate gives one plausible value; a confidence interval expresses the uncertainty from sampling. For an unknown population mean, the lab uses

$$
\bar x\ \pm\ t_{1-\alpha/2,n-1}\frac{s}{\sqrt n}.
$$

Here $\bar x$ is the sample mean, $s$ the sample SD, $n$ the number of usable observations, $1-\alpha$ the confidence level, and $t_{q,n-1}$ the $q$-quantile of Student's $t$ distribution with $n-1$ degrees of freedom. The **half-width** is critical value × SE, or `(upper - lower)/2`. Greater confidence widens the interval; more data generally narrow it. The usual interval is exact for independent normal observations and often approximate for sufficiently large samples.

**Interpretation:** in repeated sampling, a 95% interval procedure captures the fixed population mean about 95% of the time under its assumptions. For one realised interval, the mean is fixed; do not interpret it as containing 95% of observations or as a 95% posterior probability about the mean.

To simulate coverage, generate fresh samples, calculate intervals, and check `lower <= true_mean & upper >= true_mean`. Averaging these logical capture indicators gives observed coverage, which need not be exactly 0.95 in a finite simulation.

#### One-sided bounds answer directional questions

A lower bound asks how small the mean could plausibly be; an upper bound asks how large. The intervals extend infinitely in the other direction:

$$
[L,\infty),\quad L=\bar x+t_{\alpha,n-1}s/\sqrt n;
\qquad
(-\infty,U],\quad U=\bar x+t_{1-\alpha,n-1}s/\sqrt n.
$$

Use **one tail**, not $\alpha/2$. In `t.test()`, `alternative = "greater"` yields a lower bound; `"less"` yields an upper bound. Set `conf.level = 1 - alpha`.

#### Group estimates versus a difference between groups

The pharmaceutical exercises group countries by year, then plot an estimate with its limits. `geom_pointrange()` links a point estimate to an interval; a boxplot instead describes the spread of **individual values**.

For the selected NHANES groups, the target contrast is $\mu_{\text{Black}}-\mu_{\text{Hispanic}}$, estimated by the difference of sample means. `t.test(x, y, var.equal = FALSE)` calculates a **Welch** interval without assuming equal variances. A wholly positive interval supports a positive difference; a wholly negative one supports a negative difference. If it includes zero, the interval does not establish a direction at that confidence level. This comparison concerns the filtered population and does not establish a causal effect.

#### Bootstrap a statistic whose uncertainty is less convenient

For the median, the lab approximates sampling uncertainty by treating the observed sample as a stand-in population:

1. Resample $n$ values **with replacement** from the $n$ observed values.
2. Calculate the median; repeat $B$ times.
3. Take the $\alpha/2$ and $1-\alpha/2$ quantiles of the $B$ bootstrap medians.

These form a **percentile bootstrap interval**. Repeats and omissions are intentional. More repetitions stabilise endpoints, but do not add original observations or guarantee accurate coverage.

**R Functions & Techniques**

| Function | Purpose | Example |
| -------- | ------- | ------- |
| `qt()` | Obtain the critical $t$ quantiles | `qt(c(0.025, 0.975), df = length(x) - 1)` |
| `t.test()$conf.int` | Extract a mean interval | `t.test(x, conf.level = 0.95)$conf.int` |
| `t.test(x, y)` | Obtain a Welch interval for mean(x) − mean(y) | `t.test(x.bl, x.hs, var.equal = FALSE)$conf.int` |
| `%in%`, `filter()` | Define the relevant population before estimation | `filter(NHANES, Race1 %in% c("Black", "Hispanic"))` |
| `replicate()`, `sample()` | Repeat bootstrap draws and compute their medians | `replicate(2000, median(sample(x, length(x), replace = TRUE)))` |
| `quantile()` | Extract percentile endpoints | `quantile(boot_medians, c(0.025, 0.975))` |
| `list()`, `tidyr::unnest_wider()` | Keep a two-limit result per group, then expand columns | `summarise(CI = list(median_ci_boot(PC_GDP, 1000, 0.95)))` |
| `ggplot2::geom_pointrange()` | Display estimates and uncertainty together | `geom_pointrange(aes(ymin = CI_L, ymax = CI_U))` |

**How to Approach the Exercises**

- **“Estimate the mean with uncertainty” → think $t$ interval.** Clean the measurement, calculate mean/SD/usable count, choose confidence, then calculate limits. Validate custom code against `t.test()` using the same data and confidence.
- **“At least/at most”, “lower/upper bound” → consider a one-sided interval.** Identify the requested direction explicitly rather than selecting a tail from the observed result.
- **“Difference between groups” → analyse the contrast directly.** Order `x` and `y` to match the requested subtraction; do not infer the difference interval from overlap of two separate mean intervals.
- **“CI for the median” → think bootstrap percentile method.** Resample raw observations, calculate the median in every draw, and take quantiles of those medians—not quantiles of the original measurements.
- **“Per year/group” → reuse the estimator within groups.** Store each pair of limits in a list-column if necessary. Backticks in ``rename(CI_L = `2.5%`)`` allow non-standard column names created by `quantile()`.

**Common Mistakes**

- `rnorm()` expects SD: variance 144 means `sd = sqrt(144)`. Missing values must be removed consistently before calculating both $n$ and summaries.
- **Source conventions:** `mean_CI2()` returns only the finite endpoint in one-sided modes; `t.test()` returns both endpoints, including infinity. Compare the appropriate endpoint. The coverage solution generates 50 intervals although the assignment asks for 100.
- **Source error, Exercise 3b:** passing `2 * 0.05` to each one-sided bound produces a central **80%**, not 95%, interval. For the requested central 95% interval, use `alpha = 0.025` for each bound (or `mean_CI(x, 0.05)`). Remove missing measurements before calculating the mean and limits.
- **Source wording, Exercise 6c:** it asks for the “mean” and a CI on the median, but the code calculates `Med = median(PC_GDP)` and a bootstrap median CI; interpret that plotted point as a median.

<a id="week-4"></a>

### Week 4 — Linear Regression and Prediction

Source: solutions (`Week 4/W04_Solutions.Rmd`).

**Key Concepts**

#### Fit a numerical outcome, then interpret in its units

Simple linear regression summarises how a numerical outcome varies with one predictor:

$$
\hat y=b_0+b_1x,\qquad e_i=y_i-\hat y_i,
\qquad S_{\mathrm{res}}=\sum_i e_i^2.
$$

The intercept $b_0$ is the prediction at $x=0$; the slope $b_1$ is the predicted outcome change for one predictor unit. In the delivery model, slope units are **minutes per kilometre**. The intercept need not describe an observed situation. A fitted value estimates the mean outcome at those predictors; individual deliveries still vary around it.

`lm()` chooses coefficients that minimise the **sum of squared residuals** (least squares). Squaring prevents cancellation and weights larger misses more heavily. A positive residual means the observation exceeds its prediction. With an intercept, training residuals sum to zero up to numerical error: otherwise shifting the fitted line would improve its squared-error score. Zero-sum residuals do not mean zero prediction error.

#### Compare prediction error with a baseline

The lab's **average error** is MAE. Use the same observations when comparing a fitted model with the baseline that predicts the mean for everyone.

| Measure | Formula | Meaning |
| ------- | ------- | ------- |
| MAE | $n^{-1}\sum_i\lvert e_i\rvert$ | Average absolute miss, in outcome units |
| RMSE | $\sqrt{n^{-1}\sum_i e_i^2}$ | Error in outcome units, more sensitive to large misses |
| $R^2$ | $1-S_{\mathrm{res}}/\sum_i(y_i-\bar y)^2$ | Fraction of mean-baseline squared error removed |

For the same residuals, RMSE ≥ MAE. An $R^2$ of 0.76 describes a reduction in **sample squared variation**, not 76% of each penguin's mass and not a causal effect. Training $R^2$ lies in [0,1] for ordinary least squares with an intercept; this need not hold for new-data predictions.

Two useful distinctions:

- On the same observations, model RMSE / mean-baseline RMSE = $\sqrt{1-R^2}$. This is not a formula for the MAE ratio.
- `sigma(fit)` is residual standard error: $\sqrt{S_{\mathrm{res}}/(n-2)}$ for a simple regression, rather than RMSE's denominator $n$.

#### Generalisation and overfitting

**Training error** measures fit on observations used to estimate the model; **test error** measures prediction on held-out observations. Fit only on training data, predict the test rows, and compare the same metric. `set.seed()` makes the random split reproducible; it does not make the split uniquely correct.

Increasing polynomial degree gives the model more flexibility. With nested polynomial models on the same training rows, the minimum training **squared error** cannot increase: the extra coefficient could be zero. Training **MAE** is not guaranteed to fall because least squares does not optimise MAE. Test error may worsen sharply as the curve follows training noise. Nor must test error exceed training error in every individual split.

#### Multiple regression and confounding

With several predictors, $\hat y=b_0+\sum_{j=1}^p b_jx_j$. Each coefficient describes a change **holding the other predictors fixed**. A factor with $K$ levels normally contributes $K-1$ comparisons with a reference level. `speciesGentoo`, for example, compares Gentoo with reference Adelie at the same flipper length; `sexmale` compares male with reference female at the same other predictors.

Adding species can change the flipper coefficient because the simple slope mixes within-species size relationships with differences between species. The bill-depth exercise shows **Simpson's paradox**: an overall negative association despite positive slopes within every species. Choose the comparison that answers the biological question. Higher training $R^2$ need not mean better generalisation or causation.

#### Limits and estimation uncertainty

**Extrapolation** predicts outside the observed predictor range: correct arithmetic does not establish a credible relationship there. Coefficients also vary between samples. Refit on repeated samples and inspect the slopes' spread to see their sampling uncertainty; compare SEs only after considering sample size and sampling scheme. Finite-dataset subsampling without replacement need not reproduce a full-model SE.

**R Functions & Techniques**

| Function | Purpose | Example |
| -------- | ------- | ------- |
| `lm()` | Fit simple or multiple regression using a formula | `lm(body_mass_g ~ flipper_length_mm + species, data = penguins_clean)` |
| `coef()`, `fitted()`, `residuals()` | Extract coefficients, training predictions and errors | `residuals(pfit)` |
| `predict()` | Predict rows with matching predictor names | `predict(fit, newdata = data.frame(distance_km = 10))` |
| `summary()`, `sigma()` | Extract $R^2$, coefficient SEs and residual SD | `summary(pfit)$r.squared` |
| `mean(abs())`, `sqrt(mean())` | Calculate MAE and RMSE from errors | `sqrt(mean(residuals(pfit)^2))` |
| `which.min()`, `which.max()` | Locate a best grid candidate or extreme residual | `slopes[which.min(ssr_grid)]` |
| `sample()`, negative indexing | Create disjoint training/test rows | `test <- penguins_clean[-train_id, ]` |
| `poly()` | Fit increasing polynomial flexibility | `lm(body_mass_g ~ poly(flipper_length_mm, 3), data = train)` |
| `plot()`, `abline()` | Inspect observations and add a fitted straight line | `abline(pfit)` |

**How to Approach the Exercises**

- **“Predict minutes/grams from…” → think regression.** Identify outcome and predictor, inspect a scatterplot, fit `outcome ~ predictor`, interpret units, and supply matching `newdata` columns. Use unrounded coefficients for calculations.
- **“Which observation is most underpredicted?” → think positive residual.** Compute observed minus fitted and find its largest value; largest absolute error is a different question (`which.max(abs(e))`).
- **“Why is this the best line?” → inspect the fitting objective.** Compare sums of squared residuals. A slope grid with a fixed intercept searches only that slice, so its optimum need not equal the jointly fitted coefficients exactly.
- **“How much better?” → choose metric and baseline first.** Error-reduction factor = baseline error / model error; percentage reduction = `100 * (1 - model_error/baseline_error)`. State which error metric was used.
- **“Will it work for new observations?” → use held-out predictions.** Compare simpler and more flexible models on the same split. The lab uses test results to illustrate degree choice; a test set repeatedly used to select a model is no longer an untouched final assessment.
- **“After accounting for species/sex…” → think multiple regression.** Add predictors with `+`, check reference levels and interpret conditional comparisons. **“Pooled trend differs from group trends” → inspect confounding.**

**Common Mistakes**

- `summary()`'s coefficient SE is uncertainty in a coefficient; residual standard error describes outcome scatter around the fitted model. Neither is MAE.
- `poly()` uses an orthogonal basis by default: its individual coefficients are not raw $x,x^2,x^3$ coefficients. Predict through the fitted model.
- **Source slips:** Exercise 9's answer omits the requested baseline RMSE; calculate `sqrt(mean(baseline_e^2))`. The $R^2$ prose mislabels numerator/denominator; use the displayed formula. In Exercise 17's grouped plot, explicitly use `levels(penguins_clean$species)[i]` for the intended species level.

<a id="week-5"></a>

### Week 5 — Logistic Regression and Classification

Source: solutions (`Week 5/W05_Solutions.Rmd`).

**Key Concepts**

#### Model probabilities through log-odds

For a binary event, the lab defines `late = as.integer(time_min > 30)`: 1 means late, 0 means on time. Their mean is the late proportion.

A straight line can predict below 0 or above 1. Logistic regression instead models a straight line on the **log-odds** scale and transforms it to a probability:

$$
\underbrace{\log\!\left(\frac{p}{1-p}\right)}_{\text{log-odds}}
=\eta=b_0+b_1x,
\qquad \hat p=\frac{1}{1+e^{-\eta}}.
$$

Here $p=P(Y=1\mid x)$; odds $p/(1-p)$ compare event probability with non-event probability. At $p=0.5$, odds are 1 and log-odds are 0. `glm(..., family = binomial)` uses this logistic model by default. `predict()` defaults to log-odds for this model; `type = "response"` returns probabilities.

#### Interpret slopes as odds ratios

A predictor increase of $\Delta x$ adds $b_1\Delta x$ to log-odds and **multiplies odds** by $e^{b_1\Delta x}$. Thus `exp(100 * b_mass)` gives the odds ratio per 100 g, a more meaningful step than 1 g. An odds ratio above 1 means higher event odds; below 1 means lower odds.

It is not a constant probability increase: the same odds multiplier changes probabilities differently depending on their starting values. Compare predictions at relevant inputs to describe changes in **percentage points**. For one predictor and nonzero slope, the 50% probability boundary solves $b_0+b_1x=0$, giving $x=-b_0/b_1$.

#### Maximum likelihood defines the best curve

Each observation contributes the probability assigned to its actual outcome: $p_i$ if $y_i=1$, and $1-p_i$ if $y_i=0$. Assuming independent observations, multiply these contributions; taking logs turns the product into a sum:

$$
\ell(b)=\sum_i\{y_i\log p_i+(1-y_i)\log(1-p_i)\}.
$$

`glm()` seeks the coefficients with the **highest log-likelihood**, rather than the lowest sum of squared residuals. A confident wrong prediction gets a very poor log score. `logLik()` reports this fitted objective. On a coefficient grid, use `which.max()`; a fixed-intercept grid is not the same search as fitting all coefficients jointly.

#### Probabilities become decisions through a threshold

The lab predicts event 1 when `p_hat > threshold`. Changing the threshold changes decisions without refitting the model. Read `table(predicted = ..., actual = ...)` by its named dimensions:

| | Actual 1 | Actual 0 |
| --- | --- | --- |
| Predicted 1 | True positive (TP) | False positive (FP): false alarm |
| Predicted 0 | False negative (FN): miss | True negative (TN) |

$$
\text{sensitivity}=\frac{TP}{TP+FN},\quad
\text{specificity}=\frac{TN}{TN+FP},\quad
\text{accuracy}=\frac{TP+TN}{N}.
$$

Sensitivity asks what fraction of actual events were flagged; specificity asks what fraction of actual non-events were left alone. Accuracy is the correct proportion among all $N$ observations. Compare with the commonest-class baseline; accuracy can hide misses or false alarms when classes are imbalanced.

Lowering the threshold flags more observations: misses cannot increase and false alarms cannot decrease on the same fixed predictions, although counts may stay unchanged. Choose the threshold by considering the consequences of misses versus false alarms; 0.5 is not automatically best.

#### Multiple predictors and more than two classes

The penguin model `sex ~ body_mass_g + species` compares masses **within species**. Its mass slope is a conditional log-odds change; a species coefficient compares log-odds with the reference species at the same mass. Exponentiate for the corresponding odds ratio. The pooled relationship can conceal within-species differences.

For a two-level factor outcome, binomial `glm()` models the **second level**: `levels(penguins_clean$sex)` is female, male, so its probabilities mean $P(\text{male})$. This event-level convention differs from predictor factors, whose first level supplies the reference category under the lab's default contrasts.

For three species, `nnet::multinom()` fits one log-probability-ratio equation per non-reference class. With reference class 1,

$$
\log\!\left(\frac{P(Y=k\mid x)}{P(Y=1\mid x)}\right)
=b_{0k}+b_{1k}x,\qquad k=2,3.
$$

Each coefficient row compares one species with reference Adelie. Predicted class probabilities sum to 1; `predict(..., type = "probs")` returns them, while default `predict()` returns class labels. Inspect the confusion matrix to locate overlapping species.

#### Failure modes and sampling variability

- **Separation:** if predictors perfectly split the two classes, steeper coefficients can keep improving likelihood without reaching a finite maximum. Huge estimates/SEs, non-convergence and numerical 0/1 probabilities are warning signs. Representative additional data can restore overlap; larger $n$ alone does not guarantee a cure.
- **Extrapolation:** a probability in [0,1] can still lack evidence. Extreme probabilities outside observed sizes reflect the assumed curve.
- **Sampling variability:** refitting on repeated samples gives different slopes and odds ratios. Smaller samples generally give more variable estimates; separation can make ordinary SE reasoning unreliable. Within-species odds ratios need not equal, or average to, the pooled odds ratio.

**R Functions & Techniques**

| Function | Purpose | Example |
| -------- | ------- | ------- |
| `glm(..., family = binomial)` | Fit binary logistic regression | `glm(late ~ distance_km, data = deliveries, family = binomial)` |
| `predict(..., type = "response")` | Return event probabilities | `predict(logit_fit, newdata = data.frame(distance_km = 12), type = "response")` |
| `exp()`, `coef()` | Convert log-odds coefficients into odds ratios | `exp(2 * coef(logit_fit)["distance_km"])` |
| `logLik()` | Inspect the fitted log-likelihood | `logLik(logit_fit)` |
| `factor()`, `levels()`, `table()` | Fix class labels and build a readable confusion matrix | `table(predicted = factor(pred, levels = 0:1), actual = factor(y, levels = 0:1))` |
| `mean()` on comparisons | Compute classification accuracy | `mean((p_sex > 0.5) == (penguins_clean$sex == "male"))` |
| Formula `*` | Include main effects and interactions | `(body_mass_g + bill_depth_mm) * species` |
| `nnet::multinom()` | Fit a categorical outcome with more than two classes | `multinom(species ~ flipper_length_mm, data = penguins_clean)` |
| `jitter()`, `ggplot2::aes()` | Reveal overlapping points; map variables to colours | `aes(x = flipper_length_mm, y = body_mass_g, colour = sex)` |

**How to Approach the Exercises**

- **“Chance of yes/no” → think logistic regression.** Define event 1, inspect overlap, fit with `family = binomial`, and predict on the probability scale. Convert the linear predictor manually once to check understanding.
- **“Per kilometre/per 100 g” → think scaled odds ratio.** Multiply the appropriate coefficient by the requested increment before exponentiating. **“Probability difference” → subtract probabilities at the specified inputs instead.**
- **“50–50 distance” → set log-odds to zero.** For a different threshold $t$, solve $b_0+b_1x=\log(t/(1-t))$. Check slope sign before interpreting which side predicts event 1.
- **“How well does it classify?” → threshold, confusion matrix, baseline.** Confirm event coding and row/column orientation; calculate each measure using its correct actual-class denominator. Preserve both factor levels so a missing prediction class does not remove a table row.
- **“Does more flexibility help?” → compare held-out performance.** Fit on the same training rows, then predict the same test rows. Formula `a * species` expands to `a + species + a:species`, allowing predictor slopes to differ by species.
- **“Three categories” → think multinomial, not a numeric species code.** Inspect probabilities, predicted labels and class-specific confusions. **“Huge SEs/warnings” → inspect separation and data support before trusting estimates.**

**Common Mistakes**

- Odds, probabilities and log-odds have different scales. `as.integer(sex)` produces factor codes 1/2; use `as.integer(sex == "male")` for explicit 0/1 coding. Put `colour = sex` inside `aes()` to map colour to a variable; `jitter()` is only for display.
- **Source overstatements:** Exercise 5's near-match between the logistic 50% distance and the linear model's 30-minute distance is empirical; a mean crossing does not generally imply a 50% exceedance probability. The likelihood introduction overstates the case against least squares: the key here is the binomial probability model and likelihood objective, not an absence of information in binary residuals.
- Exercise 13 says training accuracy improves “as it must”; extra flexibility guarantees no worse optimum **training likelihood**, not accuracy. The reported accuracy gain is an observation for that split. Do not routinely suppress fitting warnings as its example does.

<a id="week-7"></a>

### Week 7 — Hypothesis Tests, Statistical Power and Bootstrap Tests

Source: model answers (`Week 7/W07_Assignment_ModelAnswers.Rmd`).

**Key Concepts**

#### One sample versus a benchmark

A one-sample test asks whether a population mean differs from a specified value, allowing for sampling uncertainty. For the weight estimates, write $H_0:\mu=78$ and $H_1:\mu\ne78$. The test statistic measures how many estimated standard errors separate the sample mean from the benchmark:

$$
t_0=\frac{\bar x-\mu_0}{s/\sqrt n},\qquad df=n-1.
$$

Here $\mu_0$ is the null mean, $\bar x$ the sample mean, $s$ the sample SD and $n$ the number of independent observations. A large absolute statistic is unusual under the null reference distribution, giving evidence against $H_0$.

The **p-value** is the probability, assuming $H_0$ and the model assumptions, of a statistic at least as extreme as observed. Compare it with the preselected significance level: reject if $p\le\alpha$; otherwise **fail to reject**, rather than accept/prove $H_0$. A small p-value is neither the probability that $H_0$ is true nor a measure of effect size. Report the estimated mean/difference and CI alongside it; the lab's RDI plots combine raw data, descriptive statistics and inference.

Choose the alternative from the research question **before examining the result**:

| Question | Alternative | `t.test()` argument |
| -------- | ----------- | ------------------- |
| Different from benchmark | $\mu\ne\mu_0$ | `"two.sided"` |
| Greater than benchmark | $\mu>\mu_0$ | `"greater"` |
| Less than benchmark | $\mu<\mu_0$ | `"less"` |

The corresponding CI checks the same hypothesis: compare it with $\mu_0$, **not the sample mean**. Use the matching one- or two-sided interval at confidence $1-\alpha$; see [Week 3](#week-3) for bounds and coverage.

#### Power: plan to detect a meaningful effect

**Type I error** rejects a true null; $\alpha$ controls its probability. **Type II error** misses a specified real effect; power $=1-\beta$ is the probability of detecting that effect. Low power means an inconclusive result may reflect insufficient information, not absence of an effect.

Planning needs a minimally relevant effect size (**MRES**) $\delta$, a reference SD, significance and desired power. The standardised magnitude is $d=|\mu-\mu_0|/\sigma$: an effect of 0.01 with SD 0.05 has $d=0.2$. `power.t.test()` solves for one unknown, left unspecified. Supply `delta` and `sd` in the same units, or use `delta = d, sd = 1` for a standardised calculation.

Larger samples/effects increase power; greater noise or stricter significance reduces it. A prespecified one-sided test has more power in its chosen direction. Round calculated sample sizes **up** using `ceiling()`. For `type = "one.sample"`, $n$ counts independent units; repeats measuring one unit more precisely do not create new units.

#### Assumptions and the null-centred bootstrap

Independence comes from the study design. Exact one-sample $t$ inference assumes normal observations; large-sample approximation can work with non-normal observations when the studentised mean has a suitable approximate distribution. Inspect QQ-plots and outliers. `shapiro.test()` tests normality, but with large samples it may detect tiny departures that matter little for inference. Bootstrap mean QQ-plots are a diagnostic, not proof of validity.

The lab's alternative bootstrap test constructs a reference distribution **under $H_0$**:

1. Calculate the observed $t_0$.
2. Centre the observations: $X_c=X-\bar X+\mu_0$. This retains their shape/spread while imposing the null mean.
3. Resample $X_c$ with replacement and compute a new $t^*$ in each resample.
4. Estimate the p-value from the relevant tail: `mean(t_star <= t0)` for a lower alternative, `mean(t_star >= t0)` for an upper alternative, or `mean(abs(t_star) >= abs(t0))` for two-sided inference.

Unlike the [percentile CI bootstrap](#week-3), this centres on the null and compares **studentised test statistics**. It remains an approximation requiring a representative sample and appropriate resampling assumptions.

The lab also mentions **Wilcoxon signed-rank** (a symmetric-location procedure, not a generic replacement test for the mean) and the **sign test** (tests a median/sign balance using binomial counts, with lower power in many settings). Switching tests can change the parameter being tested.

**R Functions & Techniques**

| Function | Purpose | Example |
| -------- | ------- | ------- |
| `t.test()` | Test one mean against a benchmark | `t.test(df2$Estimate, mu = 78, alternative = "two.sided")` |
| `$p.value`, `$estimate`, `$conf.int` | Extract inference instead of copying console output | `mytest$p.value` |
| `power.t.test()` | Plan sample size or calculate power | `power.t.test(delta = .01, sd = .05, power = .9, type = "one.sample", alternative = "one.sided")$n` |
| `ceiling()` | Turn the planned size into enough whole observations | `ceiling(myPower$n)` |
| `geom_qq()`, `geom_qq_line()` | Compare sample quantiles with normal quantiles | `ggplot(df.comp, aes(sample = ppv)) + geom_qq() + geom_qq_line()` |
| `shapiro.test()` | Check evidence against normality | `shapiro.test(df.comp$ppv)` |
| `replicate()`, `sample()` | Build a null bootstrap distribution of $t$ | `replicate(2000, t.test(sample(Xc, replace = TRUE), mu = mu_0)$statistic)` |
| `wilcox.test()`, `binom.test()` | Location/sign alternatives discussed in the lab | `wilcox.test(x, mu = mu_0)` |

**How to Approach the Exercises**

- **“Is this mean equal to/above/below a specified value?” → one-sample test.** State the population parameter, benchmark and direction; clean according to the question; test and interpret both p-value and interval.
- **“How many observations for 90% power?” → solve a planning problem.** Identify MRES, SD, $\alpha$ and direction; select `type`, solve for `$n`, then round up. Detecting a 0.01 effect with planned power is not a test proving the improvement is at least 0.01.
- **“Repeated runs on each problem, generalise to new problems” → identify the independent unit.** For the algorithm challenge, filter to `Full`, average Makespan within each `Instance`, then test the resulting instance means against 240 using `alternative = "less"`.
- **“Normality doubtful; bootstrap a p-value” → impose the null before resampling.** Match the simulated statistic, sample size and tail to the actual test; resampling uncentred observations would simulate around the observed effect instead.

**Common Mistakes**

- `t.test()` uses `"less"`/`"greater"`; `power.t.test()` uses `"one.sided"` for directional planning. Use full argument values instead of relying on partial matching.
- Zero bootstrap exceedances do not prove a zero p-value: finite simulations have resolution about $1/B$, where $B$ is repetitions. The source prints `p < 1/B`; treat that as a simulation-resolution label, not a rigorous upper bound on the true tail probability.
- **Source mismatch:** Question 1c requests estimates from **40–100 kg**, but its model code keeps **30–110 kg**. Follow the requested filter when reproducing that exercise. Question 3's introductory filename is stale; the supplied file and working code use `EBV-200-HybridA-performance.rds`.
- **Local data preparation:** the supplied weight CSV is a raw survey export with a long question header instead of `Estimate`. Identify and rename that measurement column to `Estimate` before using the model-answer code; do not include the other survey fields in the test.

<a id="week-8"></a>

### Week 8 — Comparing Two Populations, A/B Tests and Paired Data

Source: model answers (`Week 8/W08_Assignment_ModelAnswers.Rmd`).

**Key Concepts**

#### Independent groups: Welch's test targets a mean difference

For unrelated groups, Welch's test compares a mean difference with a null value, usually zero, without assuming equal population variances:

$$
t_0=\frac{(\bar x-\bar y)-\Delta_0}{\sqrt{s_x^2/n_x+s_y^2/n_y}}.
$$

Here $n_x,n_y$ and $s_x,s_y$ are group sizes and sample SDs; $\Delta_0$ is the hypothesised difference. The denominator combines uncertainty from both means. Welch's degrees of freedom account for unequal variances/sample sizes; `t.test(x, y)` uses it by default. The CI estimates **mean(x) − mean(y)**: its sign and whether it includes zero determine what directional claims the data support.

Formula syntax, `t.test(response ~ group, data = df)`, requires exactly two groups. R subtracts the **second factor level from the first**, so check `levels(factor(df$group))`. Do not assume the printed alternative is in the direction intended by the question.

#### A/B tests: transformation changes the estimand

The session-duration exercise compares treatment with control within age bands. Positive, right-skewed durations are transformed using `log10()` to make their distribution more symmetric. The test then concerns **mean log-duration**, not arithmetic mean duration.

Let $\Delta_{\log}=E[\log_{10}T]-E[\log_{10}C]$. Then $10^{\Delta_{\log}}$ is the ratio of geometric means. A planned 20% geometric-mean improvement corresponds to $\log_{10}(1.2)\approx0.08$. Transform CI endpoints with `10^CI` to express the same log-scale contrast as a ratio. In general, `mean(log10(x))` differs from `log10(mean(x))`; the transformation cannot establish a 20% arithmetic-mean increase without further assumptions.

#### Power, subgroup sizes and multiple testing

Splitting into age bands leaves fewer observations per test. Compare required **per-group** sample size with the count in each age-band × treatment cell, not the full dataset size. For the equal-SD planning assumption, use `power.t.test(type = "two.sample")`; here `$n` is per group. The lab also introduces `MKpower::power.welch.t.test()` for unequal planning SDs.

The **family-wise error rate (FWER)** is the chance of at least one false rejection across a family of tests. Under independent true nulls, $K$ tests each at level $\alpha$ give

$$
\operatorname{FWER}=1-(1-\alpha)^K.
$$

That independence formula motivates the lab simulation; Bonferroni and Holm do not require the tests to be independent to control FWER.

- **Bonferroni:** test each hypothesis at $\alpha/K$, or compare Bonferroni-adjusted p-values with the family $\alpha$. The A/B power calculation uses $0.05/5$ for five planned bands.
- **Holm:** order p-values from smallest to largest and compare them successively with $\alpha/K,\alpha/(K-1),\ldots$, stopping at the first failure to reject. `p.adjust(pvals, "holm")` returns adjusted values in the original order; compare those with the family $\alpha$. Holm is at least as powerful as Bonferroni for the same family.

Combining bands into younger/older groups increases observations per comparison and reduces the family to two tests, but also changes the population question. Plan the grouping and test family before inspecting significance; do not keep changing groups until something rejects.

#### Matched units: a paired test works on differences

If the same patients/problems receive both conditions, their observations are related. Form a difference per unit, $d_j=x_j-y_j$, then use a one-sample test on those differences:

$$
t_0=\frac{\bar d-\Delta_0}{s_d/\sqrt N},\qquad df=N-1.
$$

Here $N$ counts **pairs**, and $s_d$ is the SD of paired differences. Shared problem difficulty is removed by subtraction; when it induces positive correlation, pairing can greatly reduce noise. Independence is required across pairs; normality/large-sample reasoning concerns the differences. Plan paired-test power as a one-sample problem on differences (or `type = "paired"`), using their SD and the number of pairs.

For the algorithm exercise, average repeats within each Algorithm–Instance cell, then align the two methods by `Instance`. Define **no-2SH − Full**: positive means worse because Makespan is minimised. Testing `alternative = "greater"` asks whether the simplified method has larger mean Makespan. `t.test(x, y, paired = TRUE)` and `t.test(x-y)` agree when pairs and options match.

**R Functions & Techniques**

| Function | Purpose | Example |
| -------- | ------- | ------- |
| `t.test()` | Compare independent group means using Welch's method | `t.test(bp.f, bp.m, conf.level = 0.99)` |
| Formula interface and `levels()` | Check which mean is subtracted | `levels(factor(bp.df$Gender))` |
| `log10()`, `mutate()` | Transform a positive response before analysis | `mutate(df.ab1, duration.log = log10(session_duration_min))` |
| `table()` | Check actual subgroup counts | `table(df.ab1$age_band, df.ab1$group)` |
| `power.t.test()` | Plan equal-SD two-sample size with correction | `power.t.test(delta = .08, sd = .3, sig.level = .05/5, power = .8, type = "two.sample", alternative = "one.sided")$n` |
| `MKpower::power.welch.t.test()` | Plan with different group SDs | `MKpower::power.welch.t.test(delta = .5, sd1 = 1, sd2 = 1.5, power = .8)` |
| `p.adjust()` | Control the family error rate across tests | `p.adjust(pvals.raw, method = "holm")` |
| `arrange()` | Align method results by experimental unit | `arrange(df.paired.t, Algorithm, Instance)` |
| `t.test(..., paired = TRUE)` | Compare aligned observations via their differences | `t.test(x, y, paired = TRUE, alternative = "greater")` |

**How to Approach the Exercises**

- **“Two unrelated populations” → Welch; “same units under both conditions” → paired.** Choose from the design, not whichever test gives the smaller p-value. Confirm what one independent observation represents.
- **“Treatment increases duration” → put treatment first.** Within each required band, use `t.test(treatment_log, control_log, alternative = "greater")`, or explicitly reorder factor levels for the formula interface. The null remains no improvement; the 20% MRES determines planning power, not the null tested.
- **“Enough data in each subgroup?” → count cells and calculate power.** Use the outcome scale actually tested, apply the planned significance correction, and compare each group's count with the rounded-up target.
- **“Several p-values” → identify the whole family, then adjust once.** Keep all planned comparisons in `pvals.raw`, apply Holm, and compare adjusted values with 0.05. Do not filter to promising p-values before adjustment.
- **“Repeated algorithm runs on the same problems” → aggregate, match, subtract.** Use the problem ID to verify pair alignment and completeness. Without pairing, between-problem variability can obscure the algorithm difference.

**Common Mistakes**

- **Source error, Question 2f:** with alphabetic levels `control`, `treatment`, the model answer's formula test with `alternative = "greater"` tests **control > treatment**, reversing the requested question. Explicit treatment/control vectors avoid this error.
- **Source interpretation:** the 20% argument conflates log of an arithmetic mean with mean of logs. Retain the geometric-mean interpretation above. Question 2e's `mutation()` and `"25-24"` are typos: use `mutate()` and `"25-34"`, as its code does.
- Repeated runs are not extra independent pairs. Sorting separately is safe only if both methods contain exactly the same IDs; verify matching before subtracting. A non-significant unpaired result does not overturn a correctly designed paired comparison.

<a id="week-9"></a>

### Week 9 — ANOVA, Post-Hoc Comparisons and Blocking

Source: assignment and worked examples (`Week 9/W09_Assignment.Rmd`). No model answers are supplied for this week; the methods below follow its instructions, without treating unanswered exercises as lecturer results.

**Key Concepts**

#### One-way ANOVA: is there any difference among several means?

For one categorical factor with several independent groups, ANOVA tests $H_0:\mu_1=\cdots=\mu_a$ against **at least one mean differing**. It does not establish that every pair differs or identify the best group.

The model is $y_{ij}=\mu+\tau_i+\epsilon_{ij}$: observation $j$ in group $i$ equals a grand mean, a group effect and unexplained error. The test compares between-group variation with within-group noise:

$$
F=\frac{MS_{\mathrm{factor}}}{MS_E},\qquad
MS=\frac{\text{sum of squares}}{\text{degrees of freedom}}.
$$

Large $F$ values suggest that the observed separation of group means is too large to explain by within-group noise under $H_0$. For $a$ groups and $N$ total observations, the one-way degrees of freedom are $a-1$ for the factor and $N-a$ for residual error. Read `Pr(>F)` in `summary(aov(...))` and compare it with the specified $\alpha$.

Assumptions concern **independent errors**, approximate within-group normality and common error variance (**homoscedasticity**). Independence comes from the experimental design, not a diagnostic plot. Faceted QQ-plots inspect normality within each strategy; `fligner.test()` checks evidence against equal variances. A large Fligner p-value means insufficient evidence of unequal variances, not proof that they are equal. Pooled data can look non-normal merely because group means differ.

#### Post-hoc comparisons: which differences matter?

Following the lab's workflow, a significant omnibus ANOVA is followed by comparisons matching the experimental question:

| Question | Method | Comparisons for $a$ groups |
| -------- | ------ | -------------------------- |
| Every group against every other | Tukey | $a(a-1)/2$ |
| Alternatives against one reference | Dunnett | $a-1$ |

`multcomp::glht()` with `mcp()` sets up these simultaneous comparisons using the fitted model's pooled error estimate. Its summary reports multiplicity-adjusted p-values; `confint()` gives simultaneous intervals for mean differences. An interval excluding zero supports a difference for that comparison at the chosen family confidence level. An interval containing zero does not establish equivalence.

Choose comparisons before examining results. The strategy with the largest sample mean is the **point-estimate winner**, but overlapping uncertainty may prevent establishing it as uniquely best. Relevel the factor **before refitting** when a particular reference is required.

#### Complete blocks: compare algorithms on the same problems

Problem instances differ in difficulty. Comparing algorithms on the same instances creates matched observations, so isolate instance effects rather than treating all results as independent. The additive blocked model is

$$
y_{ij}=\mu+\tau_i+\beta_j+\epsilon_{ij},
$$

where $\tau_i$ is the algorithm effect and $\beta_j$ the instance/block effect. In R, use `Makespan ~ Algorithm + Instance`. The algorithm test now compares means after accounting for instance difficulty; blocking can reduce residual noise and improve precision.

For the lab's complete-block analysis, first average repeated runs within each **Algorithm–Instance** combination, giving one response per cell. Both identifiers must be factors: numeric instance IDs would imply a numerical trend instead of separate block effects. The additive analysis assumes no separately modelled algorithm-by-instance interaction; one observation per cell cannot separately estimate that interaction and residual error.

With `Full` as reference, interpret **variant − Full** contrasts carefully: Makespan is minimised, so a wholly positive interval indicates a worse variant; a wholly negative interval indicates a better variant. The latter supports improvement, while the former suggests the removed component was useful. Mere non-significance does not prove a component dispensable.

**R Functions & Techniques**

| Function | Purpose | Example |
| -------- | ------- | ------- |
| `aov()`, `summary()` | Fit and inspect a one-way ANOVA | `aov.strat <- aov(Revenue30Days ~ strategy, data = df.strat)` |
| `geom_qq()`, `facet_wrap()` | Compare normal QQ-plots within groups | `ggplot(df.strat, aes(sample = Revenue30Days)) + geom_qq() + geom_qq_line() + facet_wrap(~strategy)` |
| `fligner.test()` | Test equality of group variances | `fligner.test(Revenue30Days ~ strategy, data = df.strat)` |
| `factor()`, `relevel()` | Encode groups and set a reference | `df.cbd$Algorithm <- relevel(factor(df.cbd$Algorithm), ref = "Full")` |
| `multcomp::glht()`, `mcp()` | Specify all-pairs or reference comparisons | `glht(aov.strat, linfct = mcp(strategy = "Tukey"))` |
| `confint()` | Obtain simultaneous comparison intervals | `confint(cbd.mht, level = 0.99)$confint` |
| `group_by()`, `summarise()` | Aggregate repeated runs within each cell | `runs %>% group_by(Algorithm, Instance) %>% summarise(MeanMS = mean(Makespan), .groups = "drop")` |
| `aov()` with a block factor | Adjust algorithm comparisons for instance difficulty | `aov(MeanMS ~ Algorithm + Instance, data = df.cbd)` |

In the aggregation example, `runs` denotes the loaded `UPMSP_SA_full_results.rds` data. Apply the indicated factor conversions before fitting.

**How to Approach the Exercises**

- **“Do any of these several means differ?” → think omnibus ANOVA.** Summarise groups, inspect assumptions, fit `response ~ factor`, then interpret the factor p-value. A 99% confidence requirement means $\alpha=0.01$.
- **“Which strategies differ?” → think Tukey; “against Full/control?” → think Dunnett.** Encode factors, set the reference if needed, fit the appropriate model, then call `glht(model, linfct = mcp(Algorithm = "Dunnett"))` for the blocked algorithm case. Use adjusted p-values and simultaneous intervals, rather than uncorrected pairwise tests.
- **“Every method on every problem” → think complete blocks.** Aggregate repeated runs by method **and** problem, check that each cell is represented, and include the problem factor in the model. Read the `Algorithm` row for the research question; the `Instance` row is not a test of which algorithm wins.
- **“Which is best/by how much?” → inspect estimates, interval signs and the objective.** Revenue is maximised; Makespan is minimised. Keep the subtraction order visible in the comparison label.

**Common Mistakes**

- An overall rejection does not identify individual pairs. Changing a reference changes comparison coefficients, not the omnibus ANOVA conclusion.
- `confint(glht_result)` defaults to 95% intervals; explicitly request `level = 0.99` for Question 2. Question 1 deliberately asks for 1% omnibus significance and 5% post-hoc comparisons: track each requested level rather than using one default everywhere.
- Do not apply Holm again to p-values already adjusted by the selected `glht()` procedure. Tukey/Dunnett comparisons still rely on the fitted ANOVA assumptions.
- Keep all blocks aligned and avoid counting repeated runs as independent problem instances. Use `+ Instance`, as specified, rather than adding an unestimable full interaction to the aggregated complete-block model.

<a id="quick-reference"></a>

### Compact Reference

**Formula finder** — full formulas and variable definitions are given once above.

| Need | Go to | Remember |
| ---- | ----- | -------- |
| Positive-test posterior; mean SE | [Week 2](#week-2) | Condition on positives; SE concerns estimates |
| Mean CI; one-sided bound; bootstrap interval | [Week 3](#week-3) | Two tails versus one; resample with replacement |
| Regression; MAE/RMSE/R² | [Week 4](#week-4) | Match units, metric and baseline |
| Logit/inverse logit; scaled odds ratio; likelihood | [Week 5](#week-5) | Log-odds add; odds multiply |
| Sensitivity, specificity and accuracy | [Week 5](#week-5) | Read the conditioning denominator |
| One-sample statistic; standardised effect; null-centred bootstrap | [Week 7](#week-7) | Benchmark, SE and tail must match the hypothesis |
| Welch/paired statistics; FWER; log-scale ratios | [Week 8](#week-8) | Independent groups versus matched units; define the test family |
| ANOVA $F$ ratio; additive block model; comparison counts | [Week 9](#week-9) | Omnibus first in the lab workflow; then the relevant contrasts |

**Essential R toolkit**

- **Inspect/select:** `str()`, `levels()`, `[ ]`, `[[ ]]`, `$`, `is.na()` → [Week 1](#week-1).
- **Transform/repeat:** `select()`, `filter()`, `mutate()`, `group_by()`, `summarise()`, `map_dbl()` → [Weeks 1–2](#week-2).
- **Quantify uncertainty:** `qt()`, `t.test()$conf.int`, `replicate()`, `sample(replace = TRUE)`, `quantile()` → [Week 3](#week-3).
- **Fit/predict/evaluate:** `lm()`, `glm()`, `multinom()`, `coef()`, `predict()`, `residuals()`, `table()` → [Weeks 4–5](#week-4).
- **Test/plan/adjust:** `t.test()`, `power.t.test()`, `power.welch.t.test()`, `p.adjust()` → [Weeks 7–8](#week-7).
- **Compare several means:** `aov()`, `fligner.test()`, `relevel()`, `glht()`, `mcp()`, `confint()` → [Week 9](#week-9).

**Frequently confused concepts**

| Pair | Ask yourself |
| ---- | ------------ |
| SD vs SE | Spread of individual values, or spread of an estimator across samples? |
| Sample size vs repetitions | More observations in each estimate, or more simulated estimates? |
| Confidence interval vs data spread | Uncertainty about a parameter, or variability among observations? |
| Sensitivity vs precision | Among actual positives, or among predicted/test positives? |
| MAE vs RMSE vs $R^2$ | Absolute error, square-weighted error, or relative squared-error reduction? |
| Simple vs multiple regression | An overall association, or a comparison holding other predictors fixed? |
| Training vs test performance | Fit to observations already used, or prediction on held-out rows? |
| Probability vs class label | A model estimate, or a decision requiring a threshold? |
| Statistical significance vs practical importance | Evidence against a null, or an effect large enough to matter? |
| Significance level vs power | False-rejection control under the null, or detection probability for a specified effect? |
| Independent vs paired samples | Unrelated group members, or repeated conditions on the same units? |
| Arithmetic vs geometric mean | Average raw outcomes, or a back-transformed average of logs? |
| Omnibus ANOVA vs post-hoc tests | Does any mean differ, or which specified contrasts differ? |
| Repeated runs vs independent units | More precise measurement of one unit, or more units supporting generalisation? |
