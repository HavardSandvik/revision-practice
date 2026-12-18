# Section S2: comparing means and correlation (computer practical 2).

# ================================================================== S2.1 t-tests
S = "S2.1"
q("ST2-101", S, "What is the null hypothesis of an unpaired two-sample t-test?",
  ["the two population means are equal", "the two sample means are equal", "the two populations have equal variances",
   "the two samples are normally distributed"], "A",
  [None, "hypotheses are about populations; the sample means are known", "that is the null of an F test of variances",
   "that is the null of a normality test"],
  "The t-test asks whether the difference between the sample means is large enough to reject equal population means.", diff=1)

BEAK = "set.seed(21); island <- round(rnorm(20, 9.6, 0.8), 2); mainland <- round(rnorm(20, 10.3, 0.8), 2)"
out, v = R("ST2-102", BEAK, "t.test(island, mainland, var.equal = TRUE)",
           {"p": "t.test(island, mainland, var.equal = TRUE)$p.value"})
assert 0.001 < v["p"] < 0.05, v
q("ST2-102", S, "Beak depths (mm) of finches from an island and the mainland are compared:" + rout(out) + "Which conclusion is correct at the 5% level?",
  ["reject the null hypothesis: mean beak depth differs between the populations, being smaller on the island",
   "do not reject the null hypothesis, because t is negative", "reject the null hypothesis: island beaks are significantly deeper",
   "do not reject the null hypothesis, because the confidence interval doesn't contain the means"], "A",
  [None, "the sign of t only shows which mean is larger", "the island mean is the smaller one",
   "the interval is for the difference, and it excludes 0"],
  "p < 0.05, so the means differ. The sample estimates (and the negative interval for island − mainland) show the island mean is smaller.", kind="r")

nv("ST2-103", S, "An unpaired t-test with " + code("var.equal = TRUE") + " compares samples of 14 and 17 plants. How many degrees of freedom does it have?",
   [(29, None), (31, "used the total sample size"), (30, "subtracted 1 instead of 2"), (13, "used the smaller sample minus 1")], 29, 0,
   "For the equal-variance two-sample t-test, df = n₁ + n₂ − 2 = 14 + 17 − 2 = 29.")

nv("ST2-104", S, "A two-tailed t-test of whether a fertiliser changes yield gives p = 0.036. Before collecting the data, the researchers had predicted an increase, and the mean yield did increase. What p-value would the one-tailed test (" + code('alternative = "greater"') + ") give?",
   [(0.018, None), (0.036, "a one-tailed test in the predicted direction halves the p-value"), (0.072, "doubled instead of halving"),
    (0.982, "gave 1 − p/2, the value if the effect had been in the opposite direction")], 0.018, 3,
   "With the result in the predicted direction, only one tail counts, so p = 0.036 / 2 = 0.018.", fmt=lambda v: f"{v:g}")

PAIR = "set.seed(5); before <- round(rnorm(12, 78, 9)); after <- before - round(rnorm(12, 4, 5))"
out, v = R("ST2-105", PAIR, "t.test(before, after, paired = TRUE)", {"p": "t.test(before, after, paired = TRUE)$p.value"})
assert v["p"] < 0.05, v
q("ST2-105", S, "Resting heart rate (beats per minute) of 12 volunteers is measured before and after a training programme:" + rout(out) + "Which statement is correct?",
  ["there is evidence of a change; on average heart rate was lower after training",
   "there is evidence of a change; on average heart rate was higher after training",
   "there is no evidence of a change, because the confidence interval doesn't include 0",
   "the test is invalid because the two samples are not independent"], "A",
  [None, "the mean difference is before − after, and it is positive", "an interval that excludes 0 goes with a significant result",
   "pairing is exactly what the paired test is designed for"],
  "p < 0.05 and the mean difference (before − after) is positive, so heart rate fell after training.", kind="r")

q("ST2-106", S, "In which study should a paired t-test be used?",
  ["the same 15 dogs are offered two foods and the amount of each eaten is recorded",
   "15 dogs are given food A and 15 different dogs food B",
   "dogs of two breeds are weighed", "the mean mass of 15 dogs is compared with a published value"], "A",
  [None, "different animals: unpaired", "two independent groups: unpaired", "that's a one-sample t-test"],
  "Each dog gives a value for both foods, so each acts as its own control and the differences within dogs are analysed.", diff=1)

q("ST2-107", S, "For a paired t-test, which assumption about normality should be checked?",
  ["the differences between the paired values are approximately normal", "each of the two columns is normal separately",
   "the two columns have equal variances", "the pooled values from both columns are normal"], "A",
  [None, "the test only uses the differences", "equal variances aren't needed for a paired test",
   "pooling mixes the two conditions"],
  "A paired t-test is a one-sample t-test on the within-pair differences, so it is those differences that should be approximately normal.")

out, v = R("ST2-108", "iq <- c(108, 96, 121, 133, 115, 102, 99, 125, 117, 104, 128, 111)", 't.test(iq, mu = 100, alternative = "greater")',
           {"p": 't.test(iq, mu = 100, alternative = "greater")$p.value', "lo": 't.test(iq, mu = 100, alternative = "greater")$conf.int[1]'})
assert v["p"] < 0.01
q("ST2-108", S, "A society tests whether its members' mean IQ is above the population mean of 100, using a sample of 12 members:" + rout(out) + "What does the confidence interval, with " + code("Inf") + " at its upper end, tell them?",
  ["with 95% confidence, the members' mean IQ is above about " + f(v["lo"], 1),
   "95% of the society's members have IQs above about " + f(v["lo"], 1),
   "the interval is two-sided, but R couldn't estimate its upper limit",
   "there is a 95% probability that the sample mean is above " + f(v["lo"], 1)], "A",
  [None, "the interval is for the mean, not individuals", "a one-sided test gives a one-sided interval by design",
   "the sample mean is known exactly (113.25); the interval is about the population mean"],
  "A one-sided test (" + code('alternative = "greater"') + ") gives a one-sided confidence interval: a lower bound and an upper limit of infinity. The lower bound is above 100, matching p < 0.05.", kind="r")

WELCH = "set.seed(9); a <- round(rnorm(10, 25, 2), 1); b <- round(rnorm(16, 28, 6), 1)"
out, v = R("ST2-109", WELCH, "t.test(a, b)", {"df": "t.test(a, b)$parameter"})
q("ST2-109", S, "A student runs " + code("t.test(a, b)") + " and gets:" + rout(out) + "Why are the degrees of freedom not a whole number?",
  ["R's default is Welch's test, which estimates the df from the two variances",
   "the data contain decimals, so the df are calculated from them directly",
   "R removed missing values and estimated replacements for them",
   "R ran a paired test, whose df include a correction for pairing"], "A",
  [None, "Welch's df depend on the variances and sample sizes, not on decimal places", "R drops missing values; it doesn't estimate them",
   "a paired test needs paired = TRUE, and has df = pairs − 1"],
  code("t.test()") + " defaults to " + code("var.equal = FALSE") + ": the Welch test, whose df are estimated from the two variances and sample sizes.", kind="r")

q("ST2-110", S, "An unpaired t-test of female versus male height (x = female, y = male) gives a 95% confidence interval for the difference in means of −7.0 to −4.0 cm. What can be concluded?",
  ["the difference is significant at 5%, with females on average 4 to 7 cm shorter", "the difference is not significant, as the interval is negative",
   "females are on average 4 to 7 cm taller", "95% of females are 4 to 7 cm shorter than males"], "A",
  [None, "significance depends on whether 0 is inside the interval", "the difference is female − male, which is negative",
   "the interval is about the mean difference, not individuals"],
  "The interval for mean(x) − mean(y) excludes 0, so p < 0.05. All plausible differences are negative: females are shorter by 4 to 7 cm on average.")

nv("ST2-111", S, "A sample of 16 has mean 52 and standard deviation 4. What is the one-sample t statistic for testing a population mean of 50?",
   [(2.0, None), (0.5, "divided by the SD instead of the standard error"), (8.0, "used s/n instead of s/√n as the standard error"),
    (0.125, "divided by the SD and by √n")], 2.0, 2,
   "SE = 4/√16 = 1, so t = (52 − 50)/1 = 2.0.")

q("ST2-112", S, "Blood pressure is measured on the same 10 patients on two drugs. A student mistakenly uses an unpaired t-test. What is the most likely effect?",
  ["a larger p-value, because variation between patients is left in the error term", "a smaller p-value, because there are more degrees of freedom",
   "exactly the same p-value", "an error message, as the samples are the same size"], "A",
  [None, "the extra df rarely make up for the extra variation", "the tests use different error terms", "R runs it without complaint"],
  "Pairing removes the differences between patients. Ignoring it leaves that variation in the standard error, usually reducing power and raising p.", diff=3)

# ================================================================== S2.2 Testing for equal variances
S = "S2.2"
q("ST2-201", S, "What is the null hypothesis of " + code("var.test(x, y)") + "?",
  ["the two population variances are equal", "the two population means are equal", "the two population variances differ", "both populations are normally distributed"], "A",
  [None, "that's a t-test", "that's the alternative", "that's an assumption of the test, not its hypothesis"],
  "The F test compares two variances; its null is that their ratio is 1 (equal variances).", kind="r", diff=1)

out, v = R("ST2-202", BEAK, "var.test(island, mainland)", {"p": "var.test(island, mainland)$p.value"})
assert v["p"] > 0.1, v
q("ST2-202", S, "Before a t-test on finch beak depths, a student runs this check, planning to use the pooled-variance (Student's) t-test if its assumption is met:" + rout(out) + "Which command and reason fit their plan?",
  [code("t.test(island, mainland, var.equal = TRUE)") + ", because there's no evidence the variances differ",
   code("t.test(island, mainland, var.equal = FALSE)") + ", because the ratio is not exactly 1",
   code("t.test(island, mainland, paired = TRUE)") + ", because the variances are equal",
   code("t.test(island, mainland, var.equal = TRUE)") + ", because the F test shows the variances are equal"], "A",
  [None, "a ratio different from 1 by chance is expected", "pairing depends on the design, not the variances",
   "a non-significant test doesn't show equality; it finds no evidence of a difference"],
  "p > 0.05: no evidence the variances differ, and the confidence interval for the ratio includes 1, so the pooled-variance t-test's assumption is reasonable.", kind="r")

nv("ST2-203", S, "Two samples have variances 12.5 (x) and 5.0 (y). What F ratio does " + code("var.test(x, y)") + " report?",
   [(2.5, None), (0.4, "divided y by x"), (1.58, "used the ratio of the standard deviations"), (7.5, "subtracted the variances")], 2.5, 2,
   "F = var(x)/var(y) = 12.5/5.0 = 2.5.", kind="r")

ALERT = 'set.seed(11); dose <- rep(c("a", "b", "c"), c(7, 9, 6)); alert <- round(c(rnorm(7, 30, 6.5), rnorm(9, 26, 2.5), rnorm(6, 17, 1.2)))\nd <- data.frame(dose = factor(dose), alert); suppressPackageStartupMessages(library(car))'
out, v = R("ST2-204", ALERT, "leveneTest(alert ~ dose, data = d)", {"p": 'leveneTest(alert ~ dose, data = d)[1, "Pr(>F)"]'})
assert v["p"] < 0.05, v
q("ST2-204", S, "Before comparing mean alertness under three drug doses, a student runs:" + rout(out) + "What should they do next?",
  ["use Welch's one-way ANOVA, " + code("oneway.test()"), "use an ordinary one-way ANOVA, " + code("aov()"),
   "use the Kruskal-Wallis test, " + code("kruskal.test()"), "use three separate t-tests, " + code("t.test()")], "A",
  [None, "p < 0.05 is evidence that the variances differ, which aov() assumes are equal", "Kruskal-Wallis compares distributions; unequal spreads also affect it, and the data may be normal",
   "multiple t-tests inflate the Type I error rate"],
  "Levene's test is significant, so the equal-variance assumption of " + code("aov()") + " fails. Welch's ANOVA, " + code("oneway.test(alert ~ dose, data = d, var.equal = FALSE)") + ", doesn't assume equal variances.", kind="r")

q("ST2-205", S, "What does Levene's test with R's default " + code("center = median") + " actually analyse?",
  ["an ANOVA of each value's absolute distance from its group median", "an ANOVA of the raw values after subtracting the overall median",
   "the ratio of the largest group variance to the smallest group variance", "a chi-squared test of each group's squared distance from the overall median"], "A",
  [None, "subtracting one constant leaves the comparison of means unchanged", "that's Hartley's Fmax", "Levene's test gives an F statistic from an ANOVA"],
  "Groups with more spread have larger absolute deviations, so an ANOVA on those deviations tests equal variances. Using the median (the Brown–Forsythe version) makes it robust to non-normality.", kind="r", diff=3)

q("ST2-206", S, "Before a two-way ANOVA with factors Sex and Dosage (two levels each), how should equality of variance be checked?",
  ["Levene's test across the four Sex × Dosage cells", "separate Levene's tests for Sex and for Dosage",
   "an F test comparing the variances of the two sexes only", "a Shapiro-Wilk test within each of the four cells"], "A",
  [None, "the relevant groups are the treatment combinations", "this ignores Dosage", "that checks normality, not variance"],
  "The model assumes similar variance in every cell of the design, so compare the cells: " + code("leveneTest(y ~ interaction(Sex, Dosage))") + ".", kind="r", diff=3)

q("ST2-207", S, "Why does the ordinary unpaired t-test (" + code("var.equal = TRUE") + ") need the two variances to be similar?",
  ["it pools the two samples into one estimate of variance", "it compares the variances rather than the means",
   "the degrees of freedom depend on the variances", "R gives an error otherwise"], "A",
  [None, "it compares means", "for this test df = n₁ + n₂ − 2", "R doesn't check"],
  "The equal-variance test combines both samples into a single pooled variance. If the variances differ, that estimate is misleading; Welch's test avoids pooling.")

q("ST2-208", S, "An F test shows the variances of two independent samples differ (p = 0.003). Both samples are approximately normal. Which test compares their means?",
  [code("t.test(x, y, var.equal = FALSE)"), code("t.test(x, y, var.equal = TRUE)"), code("t.test(x, y, paired = TRUE)"), code("var.test(x, y)")], "A",
  [None, "this assumes equal variances, which has been rejected", "the samples are independent", "this compares the variances again, not the means"],
  "Welch's t-test (" + code("var.equal = FALSE") + ", R's default) doesn't assume equal variances.", kind="r")

q("ST2-209", S, "An F test of two variances gives a 95% confidence interval for the ratio of 0.33 to 1.70. What can be concluded?",
  ["there is no evidence the variances differ, as the interval includes 1", "the variances differ, as the interval doesn't include 0",
   "the first variance is larger", "the variances differ by between 0.33 and 1.70"], "A",
  [None, "for a ratio the no-difference value is 1, not 0", "the interval includes values both below and above 1",
   "the interval is for a ratio, not a difference"],
  "Equal variances means a ratio of 1. Since 1 is inside the interval, p > 0.05.", diff=3)

q("ST2-210", S, "A stacked data frame " + code("d") + " has columns " + code("mass") + " and " + code("diet") + " (four diets). Which line tests whether the variance of mass is the same for every diet?",
  [code("leveneTest(mass ~ diet, data = d)"), code("var.test(mass ~ diet, data = d)"), code("aov(mass ~ diet, data = d)"), code("shapiro.test(d$mass)")], "A",
  [None, "var.test compares only two groups", "this compares means", "this tests normality"],
  "Levene's test (from the " + code("car") + " package) compares the variances of two or more groups.", kind="r")

# ================================================================== S2.3 One-way ANOVA
S = "S2.3"
q("ST2-301", S, "Four diets are compared. Why is a one-way ANOVA preferred to six separate t-tests?",
  ["each extra test adds another chance of a false positive, so the overall Type I error rate rises",
   "t-tests can't compare means", "ANOVA doesn't need any assumptions", "ANOVA shows which pairs of diets differ"], "A",
  [None, "a t-test compares two means", "ANOVA has the same kinds of assumption", "ANOVA alone doesn't say which pairs differ"],
  "With six tests at 5% each, the chance of at least one false positive is much more than 5%. ANOVA asks one overall question first.", diff=1)

q("ST2-302", S, "What is the null hypothesis of a one-way ANOVA comparing three treatments?",
  ["all three population means are equal", "at least one population mean differs", "all three variances are equal", "the residuals are normal"], "A",
  [None, "that's the alternative", "that's an assumption, tested with Levene's test", "that's an assumption"],
  "H₀: μ₁ = μ₂ = μ₃. A significant F means at least one mean differs.", diff=1)

BEAN = 'set.seed(14); trt <- factor(rep(c("Control", "Low", "High"), each = 8), levels = c("Control", "Low", "High"))\ngrowth <- round(c(rnorm(8, 30, 3.5), rnorm(8, 37, 3.5), rnorm(8, 42, 3.5)))\nbean <- data.frame(trt, growth); m <- aov(growth ~ trt, data = bean)'
out, v = R("ST2-303", BEAN, "summary(m)", {"p": "summary(m)[[1]][1, 5]"})
assert v["p"] < 0.001
q("ST2-303", S, "Shoot growth (mm) of 24 bean seedlings under three nitrogen treatments is analysed:" + rout(out, "summary(m)") + "Which conclusion is correct?",
  ["at least one treatment mean differs from the others", "all three treatment means differ from each other",
   "the high-nitrogen treatment gives the most growth", "there is no evidence of a treatment effect"], "A",
  [None, "ANOVA alone doesn't show that every pair differs", "ANOVA doesn't say which mean is largest",
   "p is far below 0.05"],
  "The F test is highly significant, so we reject equal means. A post-hoc test such as Tukey's HSD is needed to say which pairs differ.", kind="r")

q("ST2-304", S, "An ANOVA table shows " + code("diet  3") + " and " + code("Residuals  36") + " in the Df column. How many diets and how many animals were there?",
  ["4 diets and 40 animals", "3 diets and 36 animals", "3 diets and 39 animals", "4 diets and 36 animals"], "A",
  [None, "df for the factor is groups − 1", "the factor df is one less than the number of diets", "residual df = N − number of groups"],
  "Factor df = k − 1 = 3, so k = 4. Residual df = N − k = 36, so N = 40.")

nv("ST2-305", S, "In a one-way ANOVA, the treatment sum of squares is 120 on 2 df and the residual sum of squares is 270 on 27 df. What is F?",
   [(6.0, None), (0.44, "divided the sums of squares, not the mean squares"), (12.0, "divided the treatment SS (not its mean square) by the residual mean square"),
    (0.17, "divided the residual mean square by the treatment mean square")], (120 / 2) / (270 / 27), 2,
   "Mean squares: 120/2 = 60 and 270/27 = 10. F = 60/10 = 6.0.")

out, v = R("ST2-306", ALERT, "oneway.test(alert ~ dose, data = d, var.equal = FALSE)", {"p": "oneway.test(alert ~ dose, data = d)$p.value"})
assert v["p"] < 0.01
q("ST2-306", S, "A student compares alertness under three drug doses:" + rout(out) + "Which statement is correct?",
  ["the mean alertness differs between at least two doses", "every dose differs from every other",
   "the test is invalid, as the denominator df is not a whole number", "the variances differ significantly"], "A",
  [None, "an overall test can't say that", "Welch's ANOVA estimates fractional df", "this tests means, not variances"],
  "Welch's ANOVA is significant: we reject equal means. A Games-Howell post-hoc test would show which pairs differ.", kind="r")

q("ST2-307", S, "In " + code("aov(growth ~ treatment, data = bean)") + ", what does the formula mean?",
  ["growth is the response, modelled as a function of the grouping factor treatment", "treatment is the response, predicted from growth",
   "growth and treatment are correlated", "growth is subtracted from treatment"], "A",
  [None, "the response goes on the left of ~", "aov compares means between groups", "~ means 'is modelled by'"],
  "In an R formula the response (dependent variable) is on the left of " + code("~") + " and the explanatory factor is on the right.", kind="r")

out, v = R("ST2-308", 'set.seed(14); trt <- rep(1:3, each = 8); growth <- round(c(rnorm(8, 30, 3.5), rnorm(8, 37, 3.5), rnorm(8, 42, 3.5)))', "summary(aov(growth ~ trt))")
q("ST2-308", S, "Three fertilisers, 8 plants each (24 in all), are coded 1, 2 and 3 in a column " + code("trt") + ". A student gets:" + rout(out) + "Why is there only 1 df for " + code("trt") + "?",
  [code("trt") + " is stored as numbers, so R fits a linear trend, not 3 groups",
   "one fertiliser group had no data, so only 2 groups were compared",
   code("aov()") + " always uses 1 df for a treatment, whatever its levels",
   "the residuals were not normal, so R reduced the df"], "A",
  [None, "all three groups have data: 1 + 22 = 23 = N − 1, so every plant is used", "the factor df should be groups − 1 = 2", "normality doesn't change the df"],
  "Codes stored as numbers are treated as a continuous variable (a regression on trt). Converting with " + code("factor()") + " gives the one-way ANOVA with 2 df.", kind="r", diff=3)

q("ST2-309", S, "Data in two layouts:<br>stacked: one column " + code("growth") + " and one column " + code("treatment") + "<br>unstacked: one column of growth per treatment.<br>Which layout does " + code("aov(growth ~ treatment)") + " need?",
  ["stacked", "unstacked", "either, without changes", "neither; the data must be in a matrix"], "A",
  [None, "unstacked data have no single response column", "the formula needs a response column and a factor column", "aov takes a data frame"],
  "A model formula needs all responses in one column and a factor saying which group each belongs to. " + code("unstack()") + " goes the other way, for inspecting groups separately.", kind="r")

q("ST2-310", S, "A one-way ANOVA comparing three groups gives F = 0.8. Which statement is correct?",
  ["there is no evidence that the group means differ", "the group means differ by 0.8 units on average",
   "the means differ, as F is above 0, the value expected under H₀", "an F below 1 shows the calculation has gone wrong"], "A",
  [None, "F is a ratio of mean squares, not a difference", "under H₀, F is expected to be around 1, not 0", "F below 1 happens often when H₀ is true"],
  "F = between-group mean square / within-group mean square. If the means are equal, F is around 1, so F = 0.8 gives no evidence of a difference.")

q("ST2-311", S, "A one-way ANOVA compares 5 groups of 6 animals. What are the degrees of freedom for the groups and for the residuals?",
  ["4 and 25", "5 and 30", "4 and 29", "5 and 25"], "A",
  [None, "used the numbers of groups and animals", "29 is the total df", "group df is k − 1"],
  "Group df = k − 1 = 4. Residual df = N − k = 30 − 5 = 25 (total 29).", diff=3)

q("ST2-312", S, "Which of these is not an assumption of an ordinary one-way ANOVA?",
  ["equal numbers in every group", "independent observations", "approximately normal residuals", "similar variances in the groups"], "A",
  [None, "this is an assumption", "this is an assumption", "this is an assumption (tested with Levene's test)"],
  "Group sizes can differ. The assumptions are independence, approximately normal residuals and equal variances.")

# ================================================================== S2.4 Post-hoc tests
S = "S2.4"
q("ST2-401", S, "Why is a post-hoc test such as Tukey's HSD used after a significant one-way ANOVA?",
  ["to find which pairs of groups differ while adjusting for making several comparisons", "to check the ANOVA's assumptions",
   "to make the overall ANOVA significant", "to test whether the variances are equal"], "A",
  [None, "assumptions are checked before", "it doesn't change the ANOVA", "that's Levene's test"],
  "ANOVA says the means aren't all equal; Tukey's HSD compares every pair, keeping the family-wise error rate at 5%.", diff=1)

out, v = R("ST2-402", BEAN, "TukeyHSD(m)", {"p1": "TukeyHSD(m)$trt[1, 4]", "p2": "TukeyHSD(m)$trt[2, 4]", "p3": "TukeyHSD(m)$trt[3, 4]"})
assert v["p1"] < 0.05 and v["p2"] < 0.05, v
sig3 = v["p3"] < 0.05
q("ST2-402", S, "After a significant ANOVA on bean growth, the student runs:" + rout(out, "TukeyHSD(m)") + "Which pairs of treatments differ significantly at the 5% level?",
  ["all three pairs" if sig3 else "Low–Control and High–Control only",
   "High–Control only", "none, because the ANOVA has already been done", "all three pairs" if not sig3 else "Low–Control and High–Control only"], "A",
  [None, "Low–Control also has p adj < 0.05", "the post-hoc test is how pairs are compared",
   "High–Low has p adj above 0.05" if not sig3 else "High–Low also has p adj < 0.05"],
  "Read the " + code("p adj") + " column: pairs with adjusted p below 0.05 differ. Their confidence intervals (lwr to upr) also exclude 0.", kind="r")

q("ST2-403", S, "In Tukey output, the row " + code("Low-Control  8.25  3.84  12.66  0.0003") + " appears. What does 8.25 represent?",
  ["mean of Low minus mean of Control", "mean of Control minus mean of Low", "the standard error of the difference", "the test statistic"], "A",
  [None, "the order is the first named minus the second", "it's the difference in means (diff)", "the columns are diff, lwr, upr, p adj"],
  "The " + code("diff") + " column gives the first named group's mean minus the second's; lwr and upr are its 95% family-wise confidence limits.", kind="r")

q("ST2-404", S, "In a plot of Tukey's HSD comparisons, one interval runs from −2.1 to 6.4. What does this show?",
  ["the pair doesn't differ significantly, as the interval includes 0", "the pair differs significantly, as the interval is wider than 5",
   "the first group's mean is significantly larger, as most of the interval is positive", "the estimated difference is 8.5, the width of the interval"], "A",
  [None, "width doesn't decide significance", "the interval allows either group to be larger", "the estimate is the midpoint, 2.15"],
  "A family-wise 95% interval that crosses 0 corresponds to an adjusted p-value above 0.05.")

q("ST2-405", S, "Welch's one-way ANOVA was used because the group variances differ. Which post-hoc test is appropriate?",
  ["Games-Howell", "Tukey's HSD", "a paired t-test for each pair", "Levene's test"], "A",
  [None, "Tukey relies on a common (equal) variance", "the groups aren't paired", "that tests variances, not means"],
  "Games-Howell allows unequal variances and unequal group sizes (e.g. " + code("games_howell_test()") + " in rstatix).")

nv("ST2-406", S, "Six pairwise comparisons are made with a Bonferroni correction and an overall α of 0.05. What significance level is used for each comparison?",
   [(0.05 / 6, None), (0.05, "used no correction"), (0.3, "multiplied α by the number of tests"), (0.025, "halved α as if two-tailed")], 0.05 / 6, 4,
   "Bonferroni divides α by the number of comparisons: 0.05/6 = 0.0083.")

nv("ST2-407", S, "A post-hoc test compares every pair of 5 groups. How many comparisons is that?",
   [(10, None), (5, "counted the groups"), (20, "counted each pair in both orders"), (25, "squared the number of groups")], 10, 0,
   "\\(\\binom{5}{2} = 5 × 4 / 2 = 10\\).", diff=3)

q("ST2-408", S, "Compared with the Bonferroni correction, what does Holm's method do?",
  ["controls the family-wise error rate in the same way but is less conservative, so it has more power",
   "controls the false discovery rate instead", "is more conservative, so it finds fewer differences", "doesn't adjust p-values"], "A",
  [None, "that's Benjamini–Hochberg", "it's never more conservative than Bonferroni", "it adjusts in steps"],
  "Holm's step-down method gives the same protection against Type I errors as Bonferroni, but rejects at least as many hypotheses.", diff=3)

q("ST2-409", S, "In a screen of 2000 genes, which adjustment controls the false discovery rate rather than the family-wise error rate?",
  ["Benjamini–Hochberg", "Bonferroni", "Holm", "Tukey's HSD"], "A",
  [None, "controls the family-wise error rate", "also controls the family-wise error rate", "a post-hoc test for ANOVA"],
  "Benjamini–Hochberg controls the expected proportion of false positives among the significant results, useful when many tests are run.", diff=3)

nv("ST2-410", S, "A comparison gives an unadjusted p-value of 0.012. It is one of 4 comparisons. What is its Bonferroni-adjusted p-value?",
   [(0.048, None), (0.003, "divided p by 4 instead of multiplying"), (0.012, "gave the unadjusted value"), (0.0125, "gave the per-test α, 0.05/4")], 0.048, 4,
   "Bonferroni-adjusted p = 4 × 0.012 = 0.048 (capped at 1). Compare it with 0.05.", fmt=lambda v: f"{v:g}")

# ================================================================== S2.5 Two-way ANOVA and interactions
S = "S2.5"
q("ST2-501", S, "A two-way ANOVA with factors Temperature and Nitrate tests three null hypotheses. Which is one of them?",
  ["there is no Temperature × Nitrate interaction", "the residuals are normal", "the two factors are correlated", "the variances are equal"], "A",
  [None, "that's an assumption", "factors are set by the design", "that's an assumption"],
  "The three tests are: no Temperature effect, no Nitrate effect, and no interaction (the effect of one doesn't depend on the other).", diff=1)

q("ST2-502", S, "What does " + code("aov(y ~ A * B)") + " fit?",
  ["the main effects of A and B and their interaction", "the main effects of A and B only", "only the interaction of A and B", "A multiplied by B as one new variable"], "A",
  [None, "that's y ~ A + B", "that's y ~ A:B", "the * is shorthand for terms in a formula"],
  code("A * B") + " is shorthand for " + code("A + B + A:B") + ".", kind="r")

q("ST2-503", S, "On an interaction plot of mean growth against nitrate level, with one line for each temperature, the lines cross. What does this suggest?",
  ["an interaction: the effect of nitrate depends on temperature", "no interaction", "no effect of nitrate", "the residuals are not normal"], "A",
  [None, "parallel lines suggest no interaction", "the means do change", "an interaction plot shows means, not residuals"],
  "Roughly parallel lines suggest little interaction; strongly non-parallel or crossing lines suggest one. The ANOVA gives the formal test.")

DUCK = ('set.seed(31); temp <- factor(rep(c("Cool", "Warm"), each = 24), levels = c("Cool", "Warm"))\n'
        'nit <- factor(rep(rep(c("Low", "Medium", "High"), each = 8), 2), levels = c("Low", "Medium", "High"))\n'
        'mu <- c(24, 24.5, 24, 20.5, 31, 41.5)[as.integer(interaction(nit, temp))]\n'
        'growth <- round(mu + rnorm(48, 0, 2.2)); duck <- data.frame(temp, nit, growth); m2 <- aov(growth ~ temp * nit, data = duck)')
out, v = R("ST2-504", DUCK, "summary(m2)", {"pi": "summary(m2)[[1]][3, 5]"})
assert v["pi"] < 0.001
q("ST2-504", S, "Duckweed growth is measured at two temperatures and three nitrate levels:" + rout(out, "summary(m2)") + "How should the results be interpreted?",
  ["the interaction is significant, so the effect of nitrate should be described separately at each temperature",
   "nitrate and temperature both have effects, which can be reported separately without considering the interaction",
   "the interaction is significant, so the main effects are invalid and should be removed from the model",
   "only temperature matters, because it has the largest F"], "A",
  [None, "with an interaction, each main effect averages over an effect that isn't constant", "main effects stay in the model; they just aren't interpreted on their own",
   "all three terms are significant"],
  "A significant interaction means the effect of one factor depends on the other, so look at simple effects (e.g. nitrate within each temperature) and the interaction plot.", kind="r")

out, v = R("ST2-505", DUCK, "with(duck, tapply(growth, list(temp, nit), mean))")
q("ST2-505", S, "Mean duckweed growth in each treatment cell is:" + rout(out) + "Which statement describes the pattern?",
  ["growth rises with nitrate in warm conditions but barely changes in cool conditions", "growth rises with nitrate equally at both temperatures",
   "warm cultures always grow more than cool cultures", "nitrate has no effect at either temperature"], "A",
  [None, "the rise is much steeper in warm conditions", "at low nitrate the warm cultures grow less", "it has a large effect when warm"],
  "This is an interaction: the effect of nitrate depends on temperature, and even the direction of the temperature effect changes with nitrate.", kind="r")

nv("ST2-506", S, "A 2 × 3 factorial design has 8 replicates per cell. How many degrees of freedom does the interaction term have?",
   [(2, None), (6, "multiplied the numbers of levels, not their df"), (5, "gave the df for all six cells"), (42, "gave the residual df")], 2, 0,
   "Interaction df = (2 − 1) × (3 − 1) = 2. The residual df are 48 − 6 = 42.")

q("ST2-507", S, "After a significant Temperature × Nitrate interaction, what is a good follow-up?",
  ["compare nitrate levels within each temperature separately", "compare nitrate levels averaged over both temperatures",
   "remove the interaction term and refit the model", "compare the two temperatures with a t-test"], "A",
  [None, "averaging hides that the nitrate effect differs by temperature", "removing a significant term gives a wrong model", "this ignores Nitrate and the interaction"],
  "Look at simple effects: e.g. " + code("emmeans(m2, ~ nit | temp)") + " then " + code("pairs()") + " compares nitrate levels within each temperature using the model's residual variance.", kind="r")

q("ST2-508", S, "In a 2 × 3 factorial experiment, Levene's test across the six cells is significant and a transformation doesn't help. Which approach suits the data?",
  ["a robust two-way ANOVA, e.g. WRS2's t2way() on trimmed means", "Welch's oneway.test() with the six cells treated as one factor",
   "the ordinary two-way ANOVA with aov(), ignoring the test", "Kruskal-Wallis with the six cells treated as one factor"], "A",
  [None, "this handles the variances but loses the separate main effects and interaction", "unequal variances make the ordinary ANOVA unreliable",
   "this also loses the main effects and interaction, and unequal spreads affect it too"],
  "There's no simple Welch two-way ANOVA. A robust factorial method keeps the main effects and interaction without assuming equal variances.")

q("ST2-509", S, "A two-way ANOVA (Sex × Dosage, each with two levels) finds a significant main effect of Dosage only. Is a post-hoc test needed for Dosage?",
  ["no: with only two levels, the significant effect already shows those two levels differ",
   "yes: a post-hoc test is always needed after ANOVA", "yes, to check the interaction", "no, because two-way ANOVA has no post-hoc tests"], "A",
  [None, "only factors with three or more levels need pairwise comparisons", "the interaction has its own test", "they exist, for factors with more levels"],
  "With two levels there's only one comparison. Post-hoc tests matter for factors with 3+ levels or to explore an interaction.")

nv("ST2-510", S, "In a balanced 2 × 2 design (Sex × Dose, doses a and b) the cell means are Female/a 15.75, Female/b 16.75, Male/a 11.25, Male/b 12.50. What is the main-effect mean for Female?",
   [(16.25, None), (32.5, "added the two cell means without dividing by 2"), (13.5, "gave the dose-a mean, averaging over sex"), (15.75, "gave only the dose-a cell")], 16.25, 2,
   "In a balanced design, a level's main-effect mean averages its cells: (15.75 + 16.75)/2 = 16.25.", diff=3)

q("ST2-511", S, "In two-way ANOVA output, the Sex row has p = 0.11, Dosage p = 0.67 and Sex:Dosage p = 0.96. What should be concluded?",
  ["no significant evidence for either main effect or an interaction", "Dosage has a significant effect because its p is largest",
   "there is a strong interaction", "the model is invalid"], "A",
  [None, "large p means weak evidence", "p = 0.96 means no evidence of interaction", "non-significant results don't make a model invalid"],
  "All three p-values exceed 0.05, so none of the effects is significant; no post-hoc tests are needed.", diff=1)

# ================================================================== S2.6 Correlation
S = "S2.6"
q("ST2-601", S, "Which value of a correlation coefficient shows the strongest relationship?",
  ["−0.92", "0.15", "0.50", "0.85"], "A",
  [None, "close to 0 means weak", "moderate", "0.85 is strong, but −0.92 is further from 0"],
  "Strength depends on the distance from 0; the sign only gives the direction. |−0.92| is the largest.", diff=1, ordered=True)

q("ST2-602", S, "Across towns, ice-cream sales correlate strongly with drownings (r = 0.8, p < 0.001). What can be concluded?",
  ["the variables are associated, but this doesn't show that one causes the other", "ice cream causes drowning",
   "drowning causes ice-cream sales", "the correlation must be a Type I error"], "A",
  [None, "correlation does not imply causation; both may depend on hot weather", "the direction can't be inferred", "a strong, highly significant correlation is unlikely to be chance"],
  "A significant correlation shows association. A third variable (temperature) may drive both.", diff=1)

BREATH = "set.seed(17); relaxed <- round(runif(11, 25, 85)); hyper <- round(relaxed * 1.35 + rnorm(11, 0, 9))"
out, v = R("ST2-603", BREATH, "cor.test(relaxed, hyper)", {"r": "cor(relaxed, hyper)", "p": "cor.test(relaxed, hyper)$p.value"})
assert v["r"] > 0.85
q("ST2-603", S, "Breath-holding times (s) after relaxing and after hyperventilating are recorded for 11 people:" + rout(out) + "Which statement is correct?",
  ["there is a strong positive correlation, significantly different from zero", "the correlation is weak, as p is very small",
   "hyperventilating causes longer breath-holding", "there is a strong negative correlation"], "A",
  [None, "p shows the strength of evidence, not of the correlation", "correlation doesn't show cause", "r is positive"],
  "r = " + f(v["r"], 3) + " is close to +1 and p is tiny, so we reject the null of zero correlation.", kind="r")

nv("ST2-604", S, "A Pearson correlation test on 12 pairs of values reports " + code("t = 3.1, df = ?") + ". What are the degrees of freedom?",
   [(10, None), (11, "used n − 1"), (12, "used n"), (22, "added the two sample sizes and subtracted 2")], 10, 0,
   "For a Pearson correlation test, df = n − 2 = 12 − 2 = 10, where n is the number of pairs.", kind="r")

out, v = R("ST2-605", "x <- c(10, 21, 28, 36, 44, 48, 52, 56, 58, 59, 60)\ny <- round(2^(x / 10))",
           'c(pearson = cor(x, y), spearman = cor(x, y, method = "spearman"))', {"r": "cor(x, y)", "rho": 'cor(x, y, method = "spearman")'})
assert v["rho"] == 1
q("ST2-605", S, "y rises faster and faster as x increases. In R:" + rout(out) + "Why is Spearman's rho exactly 1?",
  ["y always increases when x increases, so the ranks agree perfectly even though the relationship is curved",
   "Spearman's rho is always larger than Pearson's r", "the data are normally distributed", "Spearman ignores any value that doesn't fit"], "A",
  [None, "it can be smaller", "Spearman doesn't need normality, and these data aren't normal", "all values are used"],
  "Spearman's rho is Pearson's r applied to ranks. A perfectly monotonic relationship has identical ranks, so rho = 1; Pearson's r is below 1 because the relationship isn't linear.", kind="r")

q("ST2-606", S, "How is Spearman's rank correlation calculated?",
  ["rank each variable separately, then calculate Pearson's correlation on the ranks", "rank both variables together and sum the ranks",
   "calculate Pearson's r and then rank it", "square Pearson's r"], "A",
  [None, "that's the first step of Mann-Whitney", "rho comes from ranks of the data", "that's R²"],
  "Spearman's rho = Pearson's r on the ranks of x and the ranks of y.")

r_, n_ = 0.45, 20
tt = r_ * sqrt(n_ - 2) / sqrt(1 - r_ ** 2)
nv("ST2-607", S, "A Pearson correlation of r = 0.45 is found from 20 pairs. Using \\(t = \\dfrac{r\\sqrt{n-2}}{\\sqrt{1-r^2}}\\), what is the test statistic?",
   [(tt, None), (r_ * sqrt(n_ - 2) / (1 - r_ ** 2), "forgot the square root in the denominator"), (r_ * sqrt(n_) / sqrt(1 - r_ ** 2), "used n instead of n − 2"),
    (r_ * sqrt(n_ - 2), "left out the denominator")], tt, 2,
   "t = 0.45 × √18 / √(1 − 0.2025) = 1.909 / 0.893 = 2.14, on 18 df.", diff=3)

q("ST2-608", S, "Which situation suits Pearson's correlation rather than Spearman's?",
  ["two approximately normal variables with a straight-line relationship", "two variables measured on ranked scales",
   "a curved but always-increasing relationship", "data with an extreme outlier"], "A",
  [None, "ranks suit Spearman", "Spearman captures any monotonic relationship", "Spearman is less sensitive to outliers"],
  "Pearson's r measures linear association and its test assumes approximately normal variables.")

nv("ST2-609", S, "Two variables have r = −0.80. What proportion of the variation in one is accounted for by a linear relationship with the other?",
   [(0.64, None), (0.8, "used r instead of r²"), (0.2, "calculated 1 + r"), (0.36, "calculated 1 − r²")], 0.64, 2,
   "R² = r² = (−0.80)² = 0.64, i.e. 64%.", diff=3)

q("ST2-610", S, "One extreme outlier is added far from the other points on a scatterplot. Which coefficient is it likely to change more?",
  ["Pearson's r", "Spearman's rho", "neither", "both by the same amount"], "A",
  [None, "ranks limit the influence of extreme values", "Pearson's r is sensitive to outliers", "ranks change by at most a little"],
  "Pearson's r uses the actual values, so one extreme point can change it a lot. Spearman uses ranks, so the outlier only gets the top rank.")

Sxy, Sxx, Syy = 30.0, 50.0, 40.0
nv("ST2-611", S, "For a set of paired data, Sxy = 30, Sxx = 50 and Syy = 40. What is Pearson's r?",
   [(Sxy / sqrt(Sxx * Syy), None), (Sxy / Sxx, "gave the regression slope Sxy/Sxx"), (Sxy / (Sxx + Syy), "divided by Sxx + Syy"),
    (Sxy ** 2 / (Sxx * Syy), "gave r²")], Sxy / sqrt(Sxx * Syy), 3,
   "r = Sxy / √(Sxx Syy) = 30 / √2000 = 0.671.", diff=3)

