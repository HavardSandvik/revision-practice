# Section S3: non-parametric tests and regression (computer practical 3).

def _ranks(vals):
    """Average ranks (ties share the mean rank), as R's rank()."""
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    r = [0.0] * len(vals)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r

# ================================================================== S3.1 Binomial and sign tests
S = "S3.1"
q("ST3-101", S, "In a choice test, 20 woodlice each choose a damp or a dry chamber. What is the null hypothesis of a binomial test?",
  ["the probability of choosing damp is 0.5", "most woodlice choose damp", "the number choosing damp is normally distributed", "the two chambers are equally damp"], "A",
  [None, "that's what the experimenter may expect, not the null", "the binomial test needs no normality", "the null is about the animals' choices"],
  "With no preference, each choice is like a fair coin toss: p = 0.5.", diff=1)

out, v = R("ST3-102", "", "binom.test(15, 20, p = 0.5)", {"p": "binom.test(15, 20)$p.value"})
q("ST3-102", S, "15 of 20 woodlice choose the damp chamber:" + rout(out, "binom.test(15, 20, p = 0.5)") + "Which conclusion is correct?",
  ["there's evidence of a preference for damp, as p < 0.05", "there's no evidence of a preference, as 0.5 is inside the interval",
   "75% of all woodlice prefer damp", "the test is invalid because n is small"], "A",
  [None, "0.5 is outside the interval", "0.75 is the sample estimate; the interval shows the uncertainty", "the binomial test is exact for small samples"],
  "p = " + f(v["p"], 4) + " < 0.05: reject the null of no preference.", kind="r")

nv("ST3-103", S, "In a binomial test of 10 trials with p = 0.5, what is the probability of exactly 8 successes?",
   [(comb(10, 8) / 2 ** 10, None), (8 / 10 * 0.5, "multiplied the proportion by 0.5"), (1 / 2 ** 10, "forgot the number of arrangements, C(10, 8)"),
    ((comb(10, 8) + comb(10, 9) + 1) / 2 ** 10, "gave P(8 or more)")], comb(10, 8) / 2 ** 10, 4,
   "P(8) = C(10, 8) × 0.5¹⁰ = 45/1024 = 0.0439.", kind="calc")

nv("ST3-104", S, "A one-tailed binomial test with 10 trials and p = 0.5 observes 9 successes. What is the one-tailed p-value, P(9 or more)?",
   [((comb(10, 9) + 1) / 1024, None), (comb(10, 9) / 1024, "gave P(exactly 9) and left out 10"), (2 * (comb(10, 9) + 1) / 1024, "gave the two-tailed p-value"),
    (1 / 1024, "gave P(exactly 10)")], (comb(10, 9) + 1) / 1024, 4,
   "P(9) + P(10) = (10 + 1)/1024 = 0.0107.", diff=3)

q("ST3-105", S, "In a sign test of paired data, what is counted?",
  ["the number of pairs with a positive difference", "the sum of the sizes of the differences",
   "the sum of the ranks of the positive differences", "the number of pairs, including ties"], "A",
  [None, "the sign test uses only direction", "that's the Wilcoxon signed-rank test", "tied pairs are dropped"],
  "A sign test is a binomial test on the number of positive (or negative) differences, with p = 0.5; tied pairs are dropped.", diff=1)

out, v = R("ST3-106", "", "binom.test(11, 14)", {"p": "binom.test(11, 14)$p.value"})
q("ST3-106", S, "A panel tastes two recipes. 16 judges take part: 11 prefer the new recipe, 3 the old, and 2 can't decide. The sign test is:" + rout(out, "binom.test(11, 14)") + "Why is n = 14?",
  ["the 2 undecided judges are ties and are dropped", "the test always uses n − 2", "2 judges were outliers", "the first 14 judges are used"], "A",
  [None, "there are no degrees of freedom in a binomial test", "the sign test doesn't remove outliers", "R uses the counts it is given"],
  "Ties carry no information about direction, so they are removed: 11 + 3 = 14.", kind="r")

out, v = R("ST3-108", "", "binom.test(9, 10)$conf.int", {"lo": "binom.test(9, 10)$conf.int[1]", "hi": "binom.test(9, 10)$conf.int[2]"})
nv("ST3-108", S, "Of 10 seedlings, 9 survive a frost. A binomial test gives this 95% confidence interval for the survival probability:" + rout(out, "binom.test(9, 10)$conf.int") + "What is the sample estimate of the probability?",
   [(9 / 10, None), ((v["lo"] + v["hi"]) / 2, "took the midpoint of the interval"), (0.5, "gave binom.test's default null value, 0.5"), (1 / 10, "gave the proportion that died")], 9 / 10, 3,
   "The estimate is 9/10 = 0.900. Exact binomial intervals needn't be symmetric about it.", kind="r", diff=1)

q("ST3-109", S, "Which function performs a sign test in R, if 9 of 12 non-tied pairs show an increase?",
  [code("binom.test(9, 12)"), code("wilcox.test(9, 12)"), code("chisq.test(9, 12)"), code("t.test(9, 12)")], "A",
  [None, "needs the data, and ranks the differences", "for frequency tables", "needs the data"],
  "The sign test is a binomial test of the count of positive differences out of non-tied pairs.", kind="r", diff=1)

q("ST3-110", S, "A seed company claims 80% germination. Which R code tests whether 141 of 190 seeds germinating is consistent with that claim?",
  [code("binom.test(141, 190, p = 0.8)"), code("binom.test(141, 190)"), code("binom.test(141, 190, p = 0.2)"), code("binom.test(0.8, 190)")], "A",
  [None, "tests p = 0.5", "0.2 is the failure rate, not the germination rate", "the first argument is a count"],
  "Set the null probability to the claimed value with " + code("p = 0.8") + ".", kind="r")

# ================================================================== S3.2 Chi-squared and Fisher's exact tests
S = "S3.2"
q("ST3-201", S, "What kind of data does a chi-squared test analyse?",
  ["counts (frequencies) in categories", "means of groups", "ranks", "percentages or proportions directly"], "A",
  [None, "that's ANOVA", "that's non-parametric rank tests", "it must be the raw counts, not percentages"],
  "Chi-squared tests compare observed counts with expected counts.", diff=1)

obs = [52, 31, 17]
exp_ = [100 * 0.5, 100 * 0.3, 100 * 0.2]
X2 = sum((o - e) ** 2 / e for o, e in zip(obs, exp_))
nv("ST3-202", S, "100 offspring are classified into three phenotypes; a genetic model predicts proportions 0.5 : 0.3 : 0.2. Observed counts are 52, 31 and 17. What is the chi-squared statistic?",
   [(X2, None), (sum((o - e) ** 2 for o, e in zip(obs, exp_)), "didn't divide by the expected counts"),
    (sum((o - e) ** 2 / o for o, e in zip(obs, exp_)), "divided by observed instead of expected"),
    (sum(abs(o - e) / e for o, e in zip(obs, exp_)), "used |O − E| instead of squaring")], X2, 3,
   "Expected 50, 30, 20. χ² = 2²/50 + 1²/30 + 3²/20 = 0.08 + 0.033 + 0.45 = 0.563.")

nv("ST3-203", S, "A chi-squared test of association uses a 3 × 4 contingency table. How many degrees of freedom does it have?",
   [(6, None), (12, "used the number of cells"), (11, "used cells − 1"), (5, "added rows and columns and subtracted 2")], 6, 0,
   "df = (rows − 1)(columns − 1) = 2 × 3 = 6.")

q("ST3-204", S, "When is the chi-squared approximation unreliable?",
  ["when some expected counts are small (e.g. any below 5)", "when the observed counts are large", "when the table is larger than 2 × 2", "when the counts are not normal"], "A",
  [None, "large counts make it more accurate", "bigger tables are fine", "counts aren't required to be normal"],
  "The approximation relies on adequate expected counts; with small expected counts use Fisher's exact test (or merge categories).")

EYE = "eye <- matrix(c(30, 12, 15, 23), nrow = 2, dimnames = list(sex = c('F', 'M'), colour = c('red', 'white')))"
out, v = R("ST3-205", EYE, "chisq.test(eye)", {"p": "chisq.test(eye)$p.value"})
assert v["p"] < 0.05
q("ST3-205", S, "Eye colour in fruit flies is recorded for each sex:" + rout(out, "chisq.test(eye)") + "What does 'with Yates' continuity correction' mean?",
  ["R subtracted 0.5 from each |O − E|, as it's a 2 × 2 table", "R switched to Fisher's exact test, as it's a 2 × 2 table",
   "R merged cells with expected counts below 5 before testing", "R log-transformed the counts to make them more normal"], "A",
  [None, "this is still the chi-squared test; Fisher's is fisher.test()", "chisq.test() never merges cells", "the counts are used as they are"],
  "For 2 × 2 tables " + code("chisq.test()") + " applies Yates' correction by default, making the test slightly more conservative because counts are discrete.", kind="r", diff=3)

out, v = R("ST3-206", EYE, "chisq.test(eye)$expected", {"e": "chisq.test(eye)$expected[1, 1]"})
q("ST3-206", S, "For the fly table," + rout(out, "chisq.test(eye)$expected") + "How was the expected count for female, red found?",
  ["row total × column total ÷ grand total", "the observed count minus the mean", "grand total ÷ 4", "row total × column total ÷ 4"], "A",
  [None, "means aren't used", "that assumes equal margins", "divides by the number of cells instead of the grand total"],
  "Under independence, E = (row total × column total)/N = (45 × 42)/80 = " + f(v["e"], 3) + ".", kind="r")

q("ST3-207", S, "Which test should be used for a 2 × 2 table of counts with an expected count of 2.1 in one cell?",
  [code("fisher.test()"), code("chisq.test()") + " without correction", code("t.test()"), code("cor.test()")], "A",
  [None, "small expected counts make the approximation poor", "these are counts, not measurements", "not for frequency tables"],
  "Fisher's exact test calculates the p-value exactly and doesn't rely on large expected counts.", kind="r")

q("ST3-208", S, "A goodness-of-fit test has 4 categories with expected proportions set in advance. How many degrees of freedom?",
  ["1", "2", "3", "4"], "C",
  ["that's for a 2 × 2 table", "subtracted 2, as if a parameter had been estimated from the data", None, "used the number of categories"],
  "Goodness of fit: df = k − 1 = 3 when no parameters are estimated from the data.", ordered=True)

q("ST3-209", S, "Which line tests 3:1 Mendelian ratio for counts " + code("c(290, 110)") + "?",
  [code("chisq.test(c(290, 110), p = c(0.75, 0.25))"), code("chisq.test(c(290, 110))"), code("chisq.test(c(290, 110), p = c(3, 1))"), code("binom.test(c(0.75, 0.25))")], "A",
  [None, "tests equal proportions", "p must be probabilities summing to 1", "the counts are missing"],
  "Give the expected proportions with " + code("p =") + "; they must sum to 1.", kind="r")

q("ST3-210", S, "A chi-squared test of association between habitat and species gives p = 0.003. What does this show?",
  ["species and habitat are associated", "habitat causes the species to differ",
   "every habitat has a different set of species", "species and habitat are positively correlated"], "A",
  [None, "association isn't causation", "it shows only that the counts don't fit independence", "categorical variables have no direction"],
  "The null is independence. Rejecting it shows association (species and habitat are not independent); the residuals show which cells contribute most.")

q("ST3-211", S, "Why must a chi-squared test use raw counts, not percentages?",
  ["the statistic depends on sample size, so percentages give the wrong value", "percentages can't be negative", "R rejects decimals", "percentages always sum to 1"], "A",
  [None, "counts can't be negative either", "R accepts them but the answer is wrong", "percentages sum to 100"],
  "Converting 40 out of 80 into 50% hides how much information there is; χ² scales with N.")

# ================================================================== S3.3 Mann-Whitney U test
S = "S3.3"
q("ST3-301", S, "The Mann-Whitney U test is the non-parametric alternative to which test?",
  ["the unpaired two-sample t-test", "the paired t-test", "one-way ANOVA", "Pearson's correlation"], "A",
  [None, "that's Wilcoxon signed-rank", "that's Kruskal-Wallis", "that's Spearman"],
  "It compares two independent samples using ranks.", diff=1)

A_ = [12, 15, 9, 20, 17]
B_ = [22, 25, 18, 30, 27, 24]
rk = _ranks(A_ + B_)
RA = sum(rk[:5])
nA, nB = 5, 6
UA = RA - nA * (nA + 1) / 2
nv("ST3-302", S, "Sample A is 12, 15, 9, 20, 17 and sample B is 22, 25, 18, 30, 27, 24. All 11 values are ranked together. What is the sum of ranks for A?",
   [(RA, None), (sum(A_), "added the values, not the ranks"), (sum(rk[5:]), "gave the rank sum for B"), (sum(range(1, 6)), "ranked A on its own")], RA, 0,
   "Ranks of A: 9→1, 12→2, 15→3, 17→4, 20→6 (18 is 5). Sum = 16.")

nv("ST3-303", S, "Sample A (5 values) has rank sum 16 when ranked with sample B (6 values). What is U for A, using U = R − n(n + 1)/2?",
   [(UA, None), (16 - 6 * 7 / 2, "used B's sample size"), (16, "didn't subtract n(n + 1)/2"), (nA * nB - UA, "gave U for B")], UA, 0,
   "U = 16 − 5 × 6/2 = 16 − 15 = 1. (U for B would be 5 × 6 − 1 = 29.)", diff=3)

q("ST3-304", S, "In R, the Mann-Whitney test is run with:",
  [code("wilcox.test(a, b)"), code("wilcox.test(a, b, paired = TRUE)"), code("mann.test(a, b)"), code("kruskal.test(a, b)")], "A",
  [None, "that's the signed-rank test", "there's no such base function", "this treats b as the grouping variable, not a second sample"],
  "R calls the Mann-Whitney test the Wilcoxon rank-sum test and reports W.", kind="r", diff=1)

LIMP = "set.seed(2); grazed <- round(rexp(9, 1/12)); ungrazed <- round(rexp(10, 1/30))"
out, v = R("ST3-305", LIMP, "wilcox.test(grazed, ungrazed)", {"p": "suppressWarnings(wilcox.test(grazed, ungrazed))$p.value"})
assert v["p"] < 0.05, v
q("ST3-305", S, "Algal cover (%) in 9 grazed and 10 ungrazed rock pools is compared:" + rout(out, "wilcox.test(grazed, ungrazed)") + "Which conclusion is correct?",
  ["the distributions differ, with grazed pools tending to have less cover", "the distributions differ, with grazed pools tending to have more cover",
   "there is no evidence of a difference, as W is far below 9 × 10 = 90", "the result can't be used, as R couldn't compute an exact p-value"], "A",
  [None, "a small W means grazed values are usually the lower ones", "a small W is evidence of a difference, and p < 0.05",
   "with ties R uses a normal approximation, which is fine"],
  "p < 0.05. W counts the pairs in which a grazed value exceeds an ungrazed one; W = 9 out of a possible 90 is small, so grazed values tend to be lower.", kind="r")

q("ST3-306", S, "When would Mann-Whitney be chosen over an unpaired t-test?",
  ["the two samples are small and clearly skewed", "the two samples are paired measurements", "the data are counts in categories", "the two samples have equal variances"], "A",
  [None, "use Wilcoxon signed-rank", "use chi-squared", "equal variances suit the t-test"],
  "Rank-based tests don't assume normality, which matters most with small, skewed samples.")

q("ST3-307", S, "What does the warning 'cannot compute exact p-value with ties' mean?",
  ["some values are equal, so R uses a normal approximation for p", "the result is wrong", "the samples must be re-entered", "R used a t-test instead"], "A",
  [None, "the approximation is usually fine", "nothing needs re-entering", "it's still rank-based"],
  "Exact p-values assume no ties; with ties R approximates.", kind="r")

nv("ST3-308", S, "Two samples of 7 and 8. What is the largest value U can take?",
   [(56, None), (15, "added the sample sizes"), (28, "gave half the maximum"), (49, "squared the smaller sample size")], 56, 0,
   "U ranges from 0 to n₁n₂ = 56, with U_A + U_B = n₁n₂.", diff=3)

q("ST3-309", S, "If the two populations have distributions of the same shape, what does the Mann-Whitney test's null hypothesis amount to?",
  ["equal population medians", "equal sample means", "equal population variances", "normally distributed populations"], "A",
  [None, "hypotheses are about populations, and the test doesn't use means", "the variances are part of the shape, assumed equal", "normality isn't assumed or tested"],
  "Strictly, the null is that the two distributions are identical. If they have the same shape, they can differ only in location, so the null amounts to equal medians.", diff=3)

q("ST3-310", S, "When ranking values from two samples together, how are ties handled?",
  ["each tied value gets the mean of the ranks they would occupy", "they get the lower rank", "they are removed", "they are ranked by sample"], "A",
  [None, "that would bias the ranks", "they stay in", "the samples are pooled"],
  "E.g. two values tied for 4th and 5th each get 4.5.")

# ================================================================== S3.4 Wilcoxon signed-rank test
S = "S3.4"
q("ST3-401", S, "The Wilcoxon signed-rank test is the non-parametric alternative to:",
  ["the paired t-test", "the unpaired t-test", "ANOVA", "Fisher's exact test"], "A",
  [None, "that's Mann-Whitney", "that's Kruskal-Wallis", "for counts"],
  "It uses the ranks of the paired differences.", diff=1)

d_ = [4, -2, 7, 5, -1, 8, 3]
ar = _ranks([abs(x) for x in d_])
Vp = sum(r for r, x in zip(ar, d_) if x > 0)
Vn = sum(r for r, x in zip(ar, d_) if x < 0)
nv("ST3-402", S, "Seven paired differences (after − before) are 4, −2, 7, 5, −1, 8, 3. Rank them by size, ignoring sign. What is the sum of the ranks of the positive differences?",
   [(Vp, None), (Vn, "gave the sum for the negative differences"), (sum(x for x in d_ if x > 0), "added the differences, not ranks"),
    (28, "summed all ranks")], Vp, 0,
   "Absolute values ranked: 1→1, 2→2, 3→3, 4→4, 5→5, 7→6, 8→7. Positives: 3 + 4 + 5 + 6 + 7 = 25 (negatives: 3).")

q("ST3-403", S, "In R, the Wilcoxon signed-rank test on before/after data is:",
  [code("wilcox.test(before, after, paired = TRUE)"), code("wilcox.test(before, after)"), code("t.test(before, after, paired = TRUE)"), code("binom.test(before, after)")], "A",
  [None, "unpaired: Mann-Whitney", "parametric", "needs counts"],
  code("paired = TRUE") + " makes it the signed-rank test; R reports V, the sum of positive ranks.", kind="r", diff=1)

SLEEP = "set.seed(1); drug <- round(runif(10, 4, 8), 1); placebo <- round(drug - rexp(10, 1/1.4), 1)"
out, v = R("ST3-404", SLEEP, "wilcox.test(drug, placebo, paired = TRUE)", {"p": "suppressWarnings(wilcox.test(drug, placebo, paired = TRUE))$p.value"})
assert v["p"] < 0.05, v
q("ST3-404", S, "Hours of sleep for 10 patients on a drug and a placebo:" + rout(out, "wilcox.test(drug, placebo, paired = TRUE)") + "What does it show?",
  ["sleep differed between drug and placebo, more on the drug", "no difference, as V is large",
   "the drug reduced sleep", "the test is invalid as the samples are paired"], "A",
  [None, "V is the sum of ranks of positive differences; large V means mostly positive", "differences (drug − placebo) are mainly positive", "paired is what it needs"],
  "p < 0.05 and V is at its maximum, so the drug − placebo differences are positive.", kind="r")

q("ST3-405", S, "How are zero differences handled in the Wilcoxon signed-rank test?",
  ["they are dropped, reducing n", "they get rank 1", "they're counted as positive", "they get the mean rank"], "A",
  [None, "zeros carry no sign", "a zero has no direction to count", "a zero isn't ranked at all"],
  "A zero difference has no direction and is excluded (R warns about zeros).")

q("ST3-406", S, "What assumption does the signed-rank test make that the sign test doesn't?",
  ["the differences are roughly symmetric about their median", "the differences are normal", "equal variances", "the samples are independent"], "A",
  [None, "neither needs normality", "not relevant for paired", "the pairs are paired"],
  "Using magnitudes and signs together requires the differences to be symmetric about the median.", diff=3)

nv("ST3-407", S, "A signed-rank test on 9 non-zero differences gives V = 40. What is the sum of the ranks of the negative differences?",
   [(5, None), (40, "gave V"), (45, "gave the total"), (9, "gave n")], 5, 0,
   "All ranks sum to n(n + 1)/2 = 45, so negative ranks sum to 45 − 40 = 5.", diff=3)

q("ST3-408", S, "Why does a signed-rank test usually have more power than a sign test?",
  ["it uses the size as well as the sign of each difference", "it assumes normality", "it uses fewer pairs", "it is one-tailed"], "A",
  [None, "it doesn't", "it uses the same pairs", "either can be"],
  "Ranks preserve information about magnitude.")

q("ST3-409", S, "A researcher has the same 12 rats' maze times on two days, which are strongly skewed. Which test?",
  ["Wilcoxon signed-rank", "Mann-Whitney", "unpaired t-test", "chi-squared"], "A",
  [None, "the data are paired", "data not normal and paired", "not counts"],
  "Paired and non-normal: signed-rank.", diff=1)

q("ST3-410", S, "In " + code("wilcox.test(x, y, paired = TRUE)") + ", R's V statistic is:",
  ["the sum of ranks of the positive differences x − y", "the number of positive differences", "the mean difference", "the smaller rank sum"], "A",
  [None, "that's the sign test count", "that's a t-test summary", "some textbooks use the smaller sum, but R reports the positive one"],
  "R's V = sum of ranks where x − y > 0.", kind="r", diff=3)

# ================================================================== S3.5 Kruskal-Wallis and Dunn tests
S = "S3.5"
q("ST3-501", S, "Kruskal-Wallis is the non-parametric alternative to:",
  ["one-way ANOVA", "two-way ANOVA", "the paired t-test", "regression"], "A",
  [None, "two factors need a different method", "that's signed-rank", "regression relates two continuous variables"],
  "It compares three or more independent groups using ranks.", diff=1)

ns = [5, 5, 5]; Rs = [20, 35, 65]; N = 15
H = 12 / (N * (N + 1)) * sum(r * r / n_ for r, n_ in zip(Rs, ns)) - 3 * (N + 1)
nv("ST3-502", S, "Three groups of 5 (N = 15) have rank sums 20, 35 and 65. Using \\(H = \\frac{12}{N(N+1)}\\sum \\frac{R_i^2}{n_i} - 3(N+1)\\), what is H?",
   [(H, None), (12 / (N * (N + 1)) * sum(r * r / n_ for r, n_ in zip(Rs, ns)), "didn't subtract 3(N + 1)"),
    (12 / (N * (N + 1)) * sum(r * r / n_ for r, n_ in zip(Rs, ns)) - 3 * N, "subtracted 3N instead of 3(N + 1)"),
    (12 / (N * (N + 1)) * sum(r * r for r in Rs) - 3 * (N + 1), "didn't divide by n_i")], H, 2,
   "Σ R²/n = (400 + 1225 + 4225)/5 = 1170. H = 12/240 × 1170 − 48 = 58.5 − 48 = 10.5.")

nv("ST3-503", S, "A Kruskal-Wallis test compares 4 groups. H is compared with a chi-squared distribution with how many df?",
   [(3, None), (4, "used the number of groups"), (1, "assumed 1"), (2, "used groups − 2")], 3, 0,
   "df = k − 1 = 3.")

SNAIL = ('set.seed(2); site <- factor(rep(c("A", "B", "C"), each = 8))\n'
         'len <- round(c(rlnorm(8, 2.4, 0.4), rlnorm(8, 2.5, 0.4), rlnorm(8, 3.1, 0.4)), 1)')
out, v = R("ST3-504", SNAIL, "kruskal.test(len ~ site)", {"p": "kruskal.test(len ~ site)$p.value"})
assert v["p"] < 0.05, v
q("ST3-504", S, "Shell lengths of snails at three sites are skewed, so a student runs:" + rout(out, "kruskal.test(len ~ site)") + "What should they do next?",
  ["a post-hoc test such as Dunn's test with adjusted p-values", "nothing; the result shows all sites differ",
   "Tukey's HSD on the raw data", "a Friedman test"], "A",
  [None, "it shows at least one differs", "Tukey is for ANOVA", "Friedman is for blocked designs"],
  "Kruskal-Wallis is significant; Dunn's test (e.g. " + code("dunnTest()") + " in FSA with a Holm or BH adjustment) finds which pairs differ.", kind="r")

out, v = R("ST3-505", SNAIL, 'pairwise.wilcox.test(len, site, p.adjust.method = "holm")')
q("ST3-505", S, "After a significant Kruskal-Wallis test comparing snail shell lengths at three sites (A, B, C), a student runs:" + rout(out, 'pairwise.wilcox.test(len, site, p.adjust.method = "holm")') + "Which pairs of sites differ significantly at the 5% level?",
  ["A–C and B–C", "A–C only", "A–B and A–C", "all three pairs"], "A",
  [None, "B–C also has an adjusted p below 0.05", "A–B has p = 0.57", "A–B has p = 0.57"],
  "Each cell is a Holm-adjusted p-value for one pair: A–C 0.0019 and B–C 0.014 are below 0.05; A–B 0.57 is not.", kind="r")

q("ST3-506", S, "What is the null hypothesis of Kruskal-Wallis?",
  ["all groups come from the same distribution", "all group means are equal", "all variances equal", "ranks are normal"], "A",
  [None, "it doesn't use means", "not tested", "not assumed"],
  "Strictly, the groups have identical distributions; with similar shapes this amounts to equal medians.")

q("ST3-507", S, "Kruskal-Wallis with 2 groups gives the same p-value as which test (without continuity correction)?",
  ["Mann-Whitney U (normal approximation)", "unpaired t-test", "sign test", "chi-squared goodness of fit"], "A",
  [None, "parametric", "for paired data", "for counts"],
  "With 2 groups, Kruskal-Wallis is equivalent to the Mann-Whitney test with a normal approximation.", diff=3)

q("ST3-508", S, "The Kruskal-Wallis statistic H is large when:",
  ["the mean ranks differ a lot between groups", "the groups have similar ranks", "the samples are small", "the data are normal"], "A",
  [None, "gives small H", "size alone doesn't make H large", "irrelevant"],
  "H measures how spread out the groups' mean ranks are.", diff=1)

q("ST3-509", S, "Why is Dunn's test preferred over many separate Mann-Whitney tests after Kruskal-Wallis?",
  ["it uses the ranks from the overall Kruskal-Wallis ranking and adjusts for multiple comparisons", "it is parametric",
   "it needs fewer data", "it tests variances"], "A",
  [None, "it's rank-based", "it uses the same data", "it compares locations"],
  "Dunn's test uses the pooled ranks and corrects p-values (Bonferroni, Holm or BH).", diff=3)

q("ST3-510", S, "Which data suit a Kruskal-Wallis test?",
  ["pain scores (1–10) from three independent treatment groups", "blood pressure on the same patients at 3 times",
   "counts of 3 species in 2 habitats", "height and weight of 20 people"], "A",
  [None, "repeated measures: Friedman", "chi-squared", "correlation"],
  "Ordinal scores in independent groups.")

# ================================================================== S3.6 Friedman test
S = "S3.6"
b_, k_ = 6, 3
Rf = [9, 12, 15]
Q = 12 / (b_ * k_ * (k_ + 1)) * sum(r * r for r in Rf) - 3 * b_ * (k_ + 1)
nv("ST3-602", S, "6 judges rank 3 wines within each judge. The rank sums are 9, 12 and 15. Using \\(Q = \\frac{12}{bk(k+1)}\\sum R_j^2 - 3b(k+1)\\), what is Q?",
   [(Q, None), (12 / (b_ * k_ * (k_ + 1)) * sum(r * r for r in Rf), "didn't subtract 3b(k + 1)"),
    (12 / (18 * 19) * sum(r * r for r in Rf) - 3 * 19, "used N = 18 as in Kruskal-Wallis"),
    (12 / (b_ * k_ * (k_ + 1)) * sum(r * r for r in Rf) - 3 * (k_ + 1), "subtracted 3(k + 1) instead of 3b(k + 1)")], Q, 2,
   "ΣR² = 81 + 144 + 225 = 450. Q = 12/72 × 450 − 72 = 75 − 72 = 3.0.", diff=3)

q("ST3-603", S, "In a Friedman test, ranks are assigned:",
  ["within each block (subject), across the treatments", "across all observations together", "within each treatment", "not at all"], "A",
  [None, "that's Kruskal-Wallis", "ranking within a treatment can't compare treatments", "it's rank-based"],
  "Ranking within blocks removes differences between subjects.")

out, v = R("ST3-604", 'set.seed(2); y <- matrix(round(rnorm(24, rep(c(5, 6, 8), each = 8), 1.2), 1), ncol = 3, dimnames = list(NULL, c("A", "B", "C")))',
           "friedman.test(y)", {"p": "friedman.test(y)$p.value"})
q("ST3-604", S, "Eight people rate three products (columns A, B, C):" + rout(out, "friedman.test(y)") + "Interpret.",
  ["ratings differ among products" if v["p"] < 0.05 else "no evidence ratings differ", "no evidence ratings differ" if v["p"] < 0.05 else "ratings differ among products",
   "each product differs from every other", "the test is invalid without normality"], "A",
  [None, "p is " + ("below" if v["p"] < 0.05 else "above") + " 0.05", "needs post-hoc tests", "Friedman doesn't need normality"],
  "Friedman's chi-squared with df = k − 1 = 2.", kind="r")

q("ST3-605", S, "After a significant Friedman test, a suitable post-hoc approach is:",
  ["pairwise Wilcoxon signed-rank tests with adjusted p-values", "Tukey's HSD", "pairwise Mann-Whitney tests", "a chi-squared test"], "A",
  [None, "parametric", "the data are paired", "counts"],
  code('pairwise.wilcox.test(y, group, paired = TRUE, p.adjust.method = "holm")') + ".", kind="r")

nv("ST3-606", S, "A Friedman test compares 5 treatments on 10 subjects. What are the df of the chi-squared statistic?",
   [(4, None), (9, "used subjects − 1"), (5, "used k"), (36, "used (k − 1)(b − 1)")], 4, 0,
   "df = k − 1 = 4.")

q("ST3-607", S, "In R, " + code("friedman.test(y)") + " expects " + code("y") + " to be:",
  ["a matrix with one row per block and one column per treatment", "a vector", "a list of groups", "a data frame with one column"], "A",
  [None, "needs group and block arguments then", "not for friedman", "needs blocks"],
  "Rows are blocks, columns are treatments.", kind="r", diff=3)

q("ST3-608", S, "Which design suits Friedman?",
  ["the same 10 plots measured in spring, summer and autumn", "10 plots in each of 3 woods", "two groups of patients", "counts of bird species"], "A",
  [None, "independent: Kruskal-Wallis", "two groups", "chi-squared"],
  "Repeated measures on the same plots.")

q("ST3-609", S, "The Friedman test is the non-parametric equivalent of:",
  ["repeated-measures (or randomised block) ANOVA", "one-way ANOVA", "two-sample t-test", "correlation"], "A",
  [None, "that's Kruskal-Wallis", "that's Mann-Whitney", "that's Spearman"],
  "It handles a treatment factor with subjects as blocks.", diff=1)

q("ST3-610", S, "If every block ranks the treatments in the same order, Q is:",
  ["as large as possible", "zero", "negative", "equal to k"], "A",
  [None, "zero means equal rank sums", "Q can't be negative", "Q has no reason to equal k"],
  "Perfect agreement gives the most unequal rank sums, so Q is maximal.", diff=3)

# ================================================================== S3.7 Simple linear regression
S = "S3.7"
q("ST3-701", S, "In " + code("lm(y ~ x)") + ", which variable is the response?",
  [code("y"), code("x"), "both", "neither"], "A",
  [None, "x is the explanatory", "response on the left", "y is"],
  "Response ~ explanatory.", kind="r", diff=1)

FISH = "set.seed(12); temp <- round(runif(15, 8, 22), 1); rate <- round(0.6 + 0.085 * temp + rnorm(15, 0, 0.12), 2); m <- lm(rate ~ temp)"
out, v = R("ST3-702", FISH, "summary(m)", {"b": "coef(m)[2]", "a": "coef(m)[1]", "r2": "summary(m)$r.squared", "p": "summary(m)$coefficients[2, 4]"})
assert v["p"] < 0.001
q("ST3-702", S, "Metabolic rate of fish is regressed on water temperature (°C):" + rout(out, "summary(m)") + "What is the fitted equation?",
  ["rate = " + f(v["a"], 3) + " + " + f(v["b"], 4) + " × temp", "rate = " + f(v["b"], 4) + " + " + f(v["a"], 3) + " × temp",
   "temp = " + f(v["a"], 3) + " + " + f(v["b"], 4) + " × rate", "rate = " + f(v["r2"], 3) + " × temp"], "A",
  [None, "swapped the intercept and slope", "swapped the variables", "R² is not the slope"],
  "Intercept from (Intercept) Estimate; slope from the temp row.", kind="r")

pred = v["a"] + v["b"] * 15
nv("ST3-703", S, "Using the fitted line rate = " + f(v["a"], 3) + " + " + f(v["b"], 4) + " × temp, what rate is predicted at 15 °C?",
   [(pred, None), (v["b"] * 15, "left out the intercept"), (v["a"] + v["b"], "didn't multiply by 15"), (v["a"] * 15 + v["b"], "multiplied the intercept by temp")], pred, 2,
   "Substitute: " + f(v["a"], 3) + " + " + f(v["b"], 4) + " × 15.")

q("ST3-704", S, "In that output, what does Multiple R-squared = " + f(v["r2"], 4) + " mean?",
  ["about " + f(v["r2"] * 100, 0) + "% of the variation in rate is explained by temperature", "the slope is " + f(v["r2"], 4),
   "the correlation is " + f(v["r2"], 4), "the p-value"], "A",
  [None, "the slope is the temp Estimate", "r is the square root of R²", "the p-value is a separate entry"],
  "R² is the proportion of the variance in the response explained by the model.", kind="r")

q("ST3-705", S, "Which plot checks the assumption of constant variance (homoscedasticity) in a regression?",
  ["residuals against fitted values", "a histogram of x", "y against x only", "a boxplot of y"], "A",
  [None, "x needn't be normal", "residual plots show it more clearly", "y alone ignores the model"],
  "A funnel shape in residuals vs fitted indicates heteroscedasticity.", diff=1)

q("ST3-706", S, "The residuals of a regression form a U-shape against fitted values. What does this suggest?",
  ["the relationship is curved, not a straight line", "the variance of the residuals is constant",
   "the residuals are normally distributed", "there is one outlier in the data"], "A",
  [None, "a pattern indicates the model doesn't fit", "the shape against fitted values says nothing about normality", "a whole pattern, not one point"],
  "Systematic curvature means a straight line is the wrong model; try a quadratic term, e.g. " + code("lm(y ~ x + I(x^2))") + ".", kind="r")

q("ST3-707", S, "What does the p-value for the slope in " + code("summary(lm(y ~ x))") + " test?",
  ["whether the population slope is 0", "whether the intercept is 0", "whether the residuals are normal", "whether R² = 1"], "A",
  [None, "that's the intercept row", "that's checked with residual plots", "R² is reported, not tested against 1"],
  "A slope of 0 means no linear relationship.", kind="r")

q("ST3-708", S, "Two models are compared: linear AIC = 112.4, quadratic AIC = 104.1. Which is preferred?",
  ["the quadratic, with lower AIC by more than 2", "the linear, with higher AIC", "neither: the difference is under 2", "can't compare AIC values"], "A",
  [None, "lower AIC is better", "ΔAIC = 8.3", "models of the same data can be compared"],
  "Lower AIC is better; ΔAIC > 2 is usually taken as a meaningful improvement.", diff=3)

q("ST3-709", S, "A residual is:",
  ["the observed y minus the fitted y", "the fitted y minus x", "the slope minus the intercept", "the predicted x"], "A",
  [None, "residuals are on the y scale", "unrelated to residuals", "regression predicts y"],
  "Residual = y − ŷ.", diff=1)

q("ST3-710", S, "For a simple linear regression with 20 points, what are the residual degrees of freedom?",
  ["1", "18", "19", "20"], "B",
  ["that's the model df", None, "n − 1", "n"],
  "Two parameters (intercept and slope) are estimated: 20 − 2 = 18.", ordered=True)

q("ST3-711", S, "A regression of fish metabolic rate on temperature used fish measured between 8 °C and 22 °C. Why shouldn't it be used to predict the rate at 40 °C?",
  ["40 °C is far outside the range of the data", "the slope is negative", "R² can't be calculated at 40 °C", "temperature isn't a continuous variable"], "A",
  [None, "the slope's sign doesn't matter here", "R² describes the fit within 8–22 °C, not beyond it", "it is continuous"],
  "This is extrapolation: the relationship may not continue beyond the observed range.")
