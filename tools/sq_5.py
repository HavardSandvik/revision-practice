# Section S5: hypotheses, errors and choosing the right test (runs through all four practicals).

# ================================================================== S5.1 Hypotheses, p-values and errors
S = "S5.1"
q("ST5-101", S, "What is a p-value?",
  ["the probability of a result at least as extreme as the one observed, if the null hypothesis is true",
   "the probability that the null hypothesis is true", "the probability that the result is due to the treatment", "the size of the effect"], "A",
  [None, "p is calculated assuming H₀ is true; it isn't the probability of H₀", "that's not what it measures", "p depends on sample size, not just effect size"],
  "A small p means the data would be surprising if H₀ were true.", diff=1)

q("ST5-102", S, "What is a Type I error?",
  ["rejecting a null hypothesis that is true (a false positive)", "failing to reject a false null hypothesis", "using the wrong test", "a calculation mistake"], "A",
  [None, "that's a Type II error", "not the definition", "not the definition"],
  "Its probability is α, the significance level (usually 0.05).", diff=1)

q("ST5-103", S, "What is a Type II error?",
  ["failing to reject a false null hypothesis", "rejecting a true null hypothesis", "rejecting a false null hypothesis", "failing to reject a true null hypothesis"], "A",
  [None, "that's Type I", "that's a correct decision", "that's a correct decision"],
  "A false negative. Its probability is β; power = 1 − β.", diff=1)

q("ST5-104", S, "How does increasing the sample size affect a test, with α fixed at 0.05?",
  ["power increases, so Type II errors become less likely", "the Type I error rate increases", "power falls", "p-values always rise"], "A",
  [None, "α is fixed by the researcher", "more data gives more power", "with a real effect p tends to fall"],
  "Larger samples give smaller standard errors, so real effects are easier to detect.")

q("ST5-105", S, "A study finds p = 0.31. Which statement is correct?",
  ["there's no significant evidence against the null hypothesis", "the null hypothesis has been proved true",
   "there's a 31% chance that the null hypothesis is true", "the effect is 31% of the mean"], "A",
  [None, "absence of evidence isn't proof", "p isn't the probability of H₀", "p is not an effect size"],
  "We 'fail to reject' H₀; it hasn't been shown to be true, and the study may lack power.")

q("ST5-106", S, "Twenty independent tests are run at α = 0.05 when every null hypothesis is true. About how many significant results are expected by chance?",
  ["0", "1", "5", "20"], "B",
  ["false positives happen at rate α", None, "took α = 5% as 5 results, not 5% of 20 tests", "that's all of them"],
  "20 × 0.05 = 1. This is why multiple comparisons need correcting.", ordered=True)

nv("ST5-107", S, "Ten independent tests are run at α = 0.05, all nulls true. What is the probability of at least one false positive?",
   [(1 - 0.95 ** 10, None), (0.05, "gave the per-test rate"), (0.5, "multiplied 10 × 0.05"), (0.95 ** 10, "gave the chance of no false positives")], 1 - 0.95 ** 10, 3,
   "1 − 0.95¹⁰ = 1 − 0.599 = 0.401.", diff=3)

q("ST5-108", S, "With a very large sample, a difference of 0.1 mm in mean wing length (means about 40 mm) has p < 0.001. What is the best comment?",
  ["the difference is statistically significant but may be too small to matter biologically", "the difference must be important",
   "the test is wrong", "p < 0.001 means a large effect"], "A",
  [None, "significance isn't importance", "large samples detect small effects", "p reflects evidence, not size"],
  "Report effect sizes and confidence intervals alongside p-values.", diff=3)

q("ST5-109", S, "When should a one-tailed test be used?",
  ["when the direction was predicted before collecting the data", "whenever it gives a smaller p-value than a two-tailed test",
   "whenever the sample is too small for a two-tailed test", "whenever the data are skewed in one direction"], "A",
  [None, "choosing after seeing the data inflates Type I errors", "sample size doesn't decide it", "skew is a different issue"],
  "A one-tailed test must be justified in advance, and only if an effect in the other direction is of no interest.")

q("ST5-110", S, "Which change makes a Type I error less likely?",
  ["using α = 0.01 instead of 0.05", "using a larger sample", "using a one-tailed test", "running more tests"], "A",
  [None, "sample size affects power, not α", "α is the same in one tail", "more tests give more chances of false positives"],
  "A lower α makes rejecting H₀ harder, but also lowers power.", diff=3)

q("ST5-111", S, "What is the power of a test?",
  ["the probability of rejecting H₀ when a real effect exists", "the probability of a Type I error", "1 − p", "the size of the effect"], "A",
  [None, "that's α", "not a definition", "power depends on effect size but isn't it"],
  "Power = 1 − β.", diff=1)

# ================================================================== S5.2 Choosing the right test
S = "S5.2"
def choose(id, stem, right, wrong, why, sol, diff=2):
    q(id, S, stem, [right] + wrong, "A", [None] + why, sol, diff=diff)

choose("ST5-201", "The masses of 20 male and 20 female voles are approximately normal with similar variances. Which test compares their means?",
       "unpaired t-test", ["paired t-test", "chi-squared test of association", "Kruskal-Wallis test"],
       ["males and females are different animals", "the data are measurements, not counts", "this is for 3+ groups and uses ranks"],
       "Two independent groups, normal data, equal variances.", diff=1)

choose("ST5-203", "Numbers of each of three colour morphs of a snail are counted in woodland and in grassland. Which test asks whether morph frequency depends on habitat?",
       "chi-squared test of association", ["one-way ANOVA", "binomial test", "Kruskal-Wallis test"],
       ["counts in categories, not measurements", "this has more than two outcomes and two habitats", "no measurements to rank"],
       "A 3 × 2 table of counts.", diff=1)

choose("ST5-204", "Growth of plants under four light levels (10 plants each) is normal with similar variances. Which test?",
       "one-way ANOVA", ["unpaired t-test", "Friedman test", "two-way ANOVA"],
       ["only two groups", "different plants, not blocks", "there's only one factor"],
       "One factor with four levels, independent groups.", diff=1)

choose("ST5-205", "Tree height and trunk diameter are measured on 30 trees. Both are strongly skewed. Which test asks whether they are associated?",
       "Spearman's correlation", ["Pearson's correlation", "paired t-test", "chi-squared test of association"],
       ["needs approximately normal data", "it compares means of the same unit", "variables are continuous measurements"],
       "Two continuous variables, non-normal: rank correlation.")

choose("ST5-206", "Shell thickness of limpets from three shores is strongly skewed even after a log transformation. Which test?",
       "Kruskal-Wallis test", ["one-way ANOVA", "Mann-Whitney U test", "Friedman test"],
       ["the data aren't normal", "that's for two groups", "the shores are independent groups, not blocks"],
       "Three independent groups, non-normal.")

choose("ST5-207", "Each of 10 tasters scores four cheeses on a 1–9 scale. Which test compares the cheeses?",
       "Friedman test", ["Kruskal-Wallis test", "one-way ANOVA", "chi-squared test of association"],
       ["each taster scores all cheeses, so the data are blocked", "ordinal scores and repeated measures", "these are scores, not counts"],
       "Repeated measures with ordinal data.", diff=3)

choose("ST5-208", "Out of 30 rats, 22 turn left at a T-junction. Which test asks whether there is a preference?",
       "binomial test", ["unpaired t-test", "Spearman's correlation", "Mann-Whitney U test"],
       ["there's one count, not two samples of measurements", "nothing to correlate", "no two groups to compare"],
       "Success out of trials with p = 0.5 under H₀.", diff=1)

choose("ST5-209", "Enzyme activity is measured at three temperatures and two pH levels, with 6 replicates per combination. The data are normal. Which analysis?",
       "two-way ANOVA", ["one-way ANOVA", "Friedman test", "MANOVA"],
       ["there are two factors and possibly an interaction", "there are no blocks and the data are normal", "there is only one response"],
       "Two crossed factors.")

choose("ST5-210", "Seven measurements (length, width, mass and so on) are taken on fish from 4 lakes. The aim is to see how well the measurements can assign a fish to its lake. Which method?",
       "linear discriminant analysis", ["principal component analysis", "cluster analysis", "multiple regression"],
       ["PCA ignores the known groups", "clustering doesn't use the known lakes", "there is no single response variable"],
       "Known groups, classification: LDA.", diff=3)

choose("ST5-211", "Blood pressure of 15 patients is measured on drug A and on drug B (each patient takes both). The differences are approximately normal. Which test?",
       "paired t-test", ["unpaired t-test", "Wilcoxon signed-rank test", "one-way ANOVA"],
       ["the same patients take both drugs", "the differences are normal, so the more powerful t-test suits", "there are only two conditions, paired"],
       "Paired data, normal differences.")

choose("ST5-212", "A student wants to know which of 6 soil variables best predict the abundance of a plant (a continuous measure) across 50 quadrats. Which method?",
       "multiple regression", ["MANOVA", "chi-squared test of association", "cluster analysis"],
       ["MANOVA needs groups and several responses", "the data are continuous", "clustering doesn't predict a response"],
       "One continuous response, several predictors.", diff=3)
