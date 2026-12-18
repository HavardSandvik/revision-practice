# Section S4: multivariate methods and multiple regression (computer practical 4).

# Morphology of three synthetic beetle species: 4 correlated measurements.
BEET = ('set.seed(7); sp <- factor(rep(c("alpha", "beta", "gamma"), each = 15))\n'
        'size <- rnorm(45, c(10, 12, 14)[as.integer(sp)], 1.2)\n'
        'beet <- data.frame(sp, body = round(size + rnorm(45, 0, 0.4), 2), elytra = round(0.6 * size + rnorm(45, 0, 0.3), 2),\n'
        '  pronotum = round(0.3 * size + rnorm(45, 0, 0.2), 2), antenna = round(rnorm(45, c(5, 4, 5.5)[as.integer(sp)], 0.5), 2))\n'
        'pc <- princomp(beet[, 2:5], cor = TRUE)')

# ================================================================== S4.1 Principal component analysis
S = "S4.1"
q("ST4-101", S, "What is the main purpose of principal component analysis (PCA)?",
  ["to summarise many correlated variables with a few new variables", "to test whether the group means of several variables differ",
   "to sort the observations into groups of similar individuals", "to predict one response from several explanatory variables"], "A",
  [None, "that's MANOVA", "that's cluster analysis", "that's multiple regression"],
  "PCA rotates the data onto new, uncorrelated axes (components) ordered by how much variance they explain, so a few can keep most of the variation.", diff=1)

out, v = R("ST4-102", BEET, "summary(pc)", {"p1": "pc$sdev[1]^2 / 4", "p2": "pc$sdev[2]^2 / 4", "v1": "pc$sdev[1]^2"})
q("ST4-102", S, "PCA on four beetle measurements:" + rout(out, "summary(pc)") + "What proportion of the variance do the first two components explain together?",
  [f(v["p2"] * 100, 1) + "%", f(v["p1"] * 100, 1) + "%", f((v["p1"] + v["p2"]) * 100, 1) + "%", "100%"], "C",
  ["that's Comp.2 alone", "that's Comp.1 alone", None, "that needs all four components"],
  "Read the Cumulative Proportion under Comp.2.", kind="r", ordered=True)

q("ST4-103", S, "Why is " + code("cor = TRUE") + " used in " + code("princomp()") + " when variables are measured on different scales?",
  ["it standardises each variable, so a variable with a large variance doesn't dominate", "it removes correlated variables",
   "it makes the components correlated", "it tests the correlations"], "A",
  [None, "PCA works because the variables are correlated", "components are uncorrelated by construction", "PCA does not test"],
  "Using the correlation matrix is the same as scaling every variable to variance 1 first (" + code("prcomp(x, scale. = TRUE)") + ").", kind="r")

nv("ST4-104", S, "In a PCA of 4 standardised variables, the first component has standard deviation " + f(sqrt(2.6), 4) + ". What proportion of the total variance does it explain?",
   [(2.6 / 4, None), (sqrt(2.6) / 4, "used the standard deviation, not the variance (eigenvalue)"), (2.6, "gave the eigenvalue"), (sqrt(2.6) / 2, "divided the SD by √4")], 2.6 / 4, 3,
   "Eigenvalue = SD² = 2.6. With standardised data the total variance is the number of variables, 4. 2.6/4 = 0.65.", diff=3)

q("ST4-105", S, "Using the Kaiser criterion on a PCA of standardised data, which components are kept?",
  ["those with eigenvalue (variance) greater than 1", "those that explain more than 50%", "the first two always", "those with negative loadings"], "A",
  [None, "usually only one could", "the number depends on the data", "the sign of loadings is arbitrary"],
  "A component with eigenvalue > 1 explains more than one original variable's worth of variance.")

q("ST4-106", S, "On a scree plot, where is the usual cut-off for the number of components?",
  ["at the elbow, where the curve levels off", "where the line crosses zero", "at the highest point", "at the last component"], "A",
  [None, "variances are never negative", "that's always Comp.1", "that keeps everything"],
  "After the elbow, extra components add little variance.", diff=1)

out, v = R("ST4-107", BEET, "print(loadings(pc), cutoff = 0)", {"a": "loadings(pc)['antenna', 2]"})
q("ST4-107", S, "The loadings of the beetle PCA are:" + rout(out, "print(loadings(pc), cutoff = 0)") + "Which interpretation of Comp.1 fits best?",
  ["overall size: body, elytra and pronotum load strongly with the same sign", "antenna length alone",
   "a contrast of body against elytra", "nothing, as loadings can't be interpreted"], "A",
  [None, "antenna loads mainly on Comp.2", "they have the same sign", "large loadings show which variables a component reflects"],
  "Variables with large loadings of the same sign move together along that component. The signs of a whole component can flip without changing its meaning.", kind="r", diff=3)

q("ST4-108", S, "On a PCA biplot, two variable arrows point in almost the same direction. What does this suggest?",
  ["the two variables are strongly positively correlated", "they are uncorrelated", "they are negatively correlated", "they have equal means"], "A",
  [None, "that's arrows at right angles", "that's arrows pointing opposite ways", "biplots don't show means"],
  "The angle between arrows reflects the correlation between variables.")

q("ST4-109", S, "How many principal components can a PCA of 6 variables on 40 individuals produce?",
  ["5", "6", "39", "40"], "B",
  ["no component is lost: there is one per variable", None, "the number of individuals minus 1 doesn't set it", "the number of individuals doesn't set it"],
  "There are as many components as variables (when there are more individuals than variables).", ordered=True)

q("ST4-110", S, "What are PCA scores?",
  ["the coordinates of each individual on the components", "the variances of the components", "the correlations of variables with each other", "p-values"], "A",
  [None, "those are eigenvalues", "that's the correlation matrix", "PCA has no p-values"],
  code("pc$scores") + " gives each individual's position, used for plotting individuals on Comp.1 vs Comp.2.", kind="r")

# ================================================================== S4.2 MANOVA and discriminant analysis
S = "S4.2"
q("ST4-201", S, "When is MANOVA used rather than several separate ANOVAs?",
  ["to test whether groups differ on several response variables considered together", "when there is only one response variable",
   "to test variances", "to cluster observations"], "A",
  [None, "that's ANOVA", "that's Levene's test", "that's cluster analysis"],
  "MANOVA tests group differences in the vector of means, accounting for correlations between responses and controlling the error rate.", diff=1)

out, v = R("ST4-202", BEET, "summary(manova(cbind(body, elytra, pronotum, antenna) ~ sp, data = beet))",
           {"p": 'summary(manova(cbind(body, elytra, pronotum, antenna) ~ sp, data = beet))$stats[1, 6]'})
assert v["p"] < 0.001
q("ST4-202", S, "A MANOVA of four beetle measurements:" + rout(out) + "Which conclusion is correct?",
  ["the species differ in their combination of measurements", "every measurement differs between all three species",
   "the species don't differ", "the test is invalid because Pillai is below 1"], "A",
  [None, "follow-up tests would be needed", "p is tiny", "Pillai's trace can be above 1: its maximum here is 2"],
  "Pillai's trace is significant: the multivariate means differ. Follow-ups (separate ANOVAs, LDA) show how.", kind="r")

q("ST4-203", S, "What is the main aim of linear discriminant analysis (LDA)?",
  ["to find combinations of variables that best separate known groups, and classify individuals", "to reduce variables without using groups",
   "to find groups when none are known", "to test normality"], "A",
  [None, "that's PCA", "that's cluster analysis", "it assumes approximate multivariate normality, but doesn't test it"],
  "LDA is supervised: it uses the known groups.", diff=1)

out, v = R("ST4-204", BEET + "\nsuppressPackageStartupMessages(library(MASS)); fit <- lda(sp ~ body + elytra + pronotum + antenna, data = beet)\ntab <- table(actual = beet$sp, predicted = predict(fit)$class)",
           "tab", {"acc": "sum(diag(tab)) / sum(tab)", "ok": "sum(diag(tab))"})
nv("ST4-204", S, "An LDA classifies the 45 beetles:" + rout(out, "tab") + "What proportion are classified correctly?",
   [(v["acc"], None), (1 - v["acc"], "gave the misclassification rate"), (v["ok"] / 3 / 45, "divided the correct count by the number of groups as well"),
    (1 / 3, "gave the chance level for three groups")], v["acc"], 3,
   "Correct = the diagonal: " + f(v["ok"], 0) + " of 45.", kind="r")

q("ST4-205", S, "Why might the accuracy of an LDA tested on the same data used to fit it be over-optimistic?",
  ["the discriminant functions were fitted to those same individuals", "LDA always underestimates accuracy on its own data",
   "R prints the confusion matrix with rows and columns swapped", "LDA can only classify the individuals it was fitted to"], "A",
  [None, "it tends to overestimate", "transposing wouldn't change the diagonal anyway", "it can classify new data with predict()"],
  "The model is tuned to those data. Cross-validation (" + code("CV = TRUE") + ", leave-one-out) or a separate test set gives a fairer estimate.", kind="r", diff=3)

q("ST4-206", S, "In MANOVA output, why is Pillai's trace often preferred to Wilks' lambda?",
  ["it is more robust to violations of the assumptions", "it is always more significant", "it doesn't need groups", "it is easier to calculate by hand"], "A",
  [None, "not always", "MANOVA compares groups", "ease of hand calculation isn't the reason"],
  "Pillai's trace holds up better when assumptions such as equal covariance matrices are not fully met.", diff=3)

q("ST4-207", S, "How many linear discriminants can LDA find for 3 groups and 4 variables?",
  ["2", "3", "4", "12"], "A",
  [None, "used the number of groups", "used the number of variables", "multiplied groups by variables"],
  "min(k − 1, p) = min(2, 4) = 2.", diff=3, ordered=True)

q("ST4-208", S, "What does the 'proportion of trace' for LD1 in LDA output show?",
  ["the share of the between-group separation captured by LD1", "the proportion correctly classified", "the variance explained in each variable", "the p-value"], "A",
  [None, "that's from the confusion matrix", "that's like a PCA summary", "LDA output has no p-value"],
  "LD1 explains the largest share of separation between groups.", kind="r")

q("ST4-209", S, "A MANOVA is significant. What would be a sensible next step?",
  ["separate ANOVAs on each response variable", "a t-test comparing Pillai's trace with 1",
   "a cluster analysis of the response variables", "nothing: every group differs on every variable"], "A",
  [None, "Pillai's trace isn't compared with a t-test", "clustering doesn't explain group differences", "only an overall difference is shown"],
  "Follow-ups such as " + code("summary.aov()") + " on the MANOVA, or an LDA, show which responses drive the difference.", kind="r")

q("ST4-210", S, "On a plot of LD1 against LD2 scores, the three species form well-separated clouds. What does this mean?",
  ["the discriminant functions separate the species well, so classification should be accurate", "the variables are uncorrelated",
   "the species have equal means", "PCA failed"], "A",
  [None, "the plot doesn't show that", "they'd overlap", "LDA and PCA are separate analyses"],
  "Clear separation on the discriminant axes means few misclassifications.")

# ================================================================== S4.3 Cluster analysis
S = "S4.3"
q("ST4-301", S, "How does hierarchical clustering differ from LDA?",
  ["clustering doesn't use known group labels", "clustering needs the group labels in advance",
   "clustering gives a p-value for each group", "clustering needs normally distributed variables"], "A",
  [None, "that's LDA", "it's descriptive", "it only needs distances"],
  "Cluster analysis is unsupervised: it finds groups from similarity alone. LDA is supervised.", diff=1)

q("ST4-302", S, "Why is " + code("scale()") + " usually applied before " + code("dist()") + " in cluster analysis?",
  ["so variables measured on larger scales don't dominate the distances", "to remove outliers", "to make the data normal", "dist() requires it"], "A",
  [None, "scaling keeps outliers", "scaling doesn't change shape", "it runs on unscaled data"],
  "Distances add up differences across variables; unscaled, a variable in mm would outweigh one in m.", kind="r")

q("ST4-303", S, "In complete linkage, the distance between two clusters is:",
  ["the largest distance between any member of one and any member of the other", "the smallest such distance",
   "the average of all such distances", "the distance between their centres"], "A",
  [None, "that's single linkage", "that's average linkage (UPGMA)", "that's centroid linkage"],
  "Complete linkage tends to give compact clusters.")

nv("ST4-304", S, "Points A and B are at (1, 2) and (4, 6). What is the Euclidean distance between them?",
   [(5, None), (7, "added the differences (Manhattan distance)"), (25, "forgot the square root"), (3.5, "averaged the differences")], 5, 1,
   "√((4 − 1)² + (6 − 2)²) = √25 = 5.", diff=1)

q("ST4-305", S, "What does a cophenetic correlation close to 1 indicate?",
  ["the dendrogram represents the original distances well", "the clusters are significant", "there are exactly two clusters", "the variables are correlated"], "A",
  [None, "it's descriptive, not a test", "it doesn't count clusters", "it compares distances"],
  "It correlates the original distances with the heights at which pairs join on the tree.", kind="r", diff=3)

out, v = R("ST4-306", BEET + "\nd <- dist(scale(beet[, 2:5]))\nhc <- list(complete = hclust(d, 'complete'), single = hclust(d, 'single'), average = hclust(d, 'average'))",
           "sapply(hc, function(h) cor(d, cophenetic(h)))", {"c": "cor(d, cophenetic(hc$complete))", "s": "cor(d, cophenetic(hc$single))", "a": "cor(d, cophenetic(hc$average))"})
best = max(("complete", v["c"]), ("single", v["s"]), ("average", v["a"]), key=lambda t: t[1])[0]
others = [m for m in ("complete", "single", "average") if m != best]
q("ST4-306", S, "Cophenetic correlations for three linkage methods on the beetle data:" + rout(out) + "Which dendrogram best preserves the original distances?",
  [best, others[0], others[1], "none; all are below 1"], "A",
  [None, "it has a lower value", "it has a lower value", "values near 1 are good; they needn't be exactly 1"],
  "The method with the highest cophenetic correlation fits the distances best (average linkage often does).", kind="r")

q("ST4-307", S, "What does " + code("rect.hclust(hc, k = 3)") + " do?",
  ["draws boxes around the 3 clusters formed by cutting the tree", "runs a test for 3 clusters", "removes 3 outliers", "makes 3 new trees"], "A",
  [None, "it's graphical", "it removes nothing", "it annotates the existing plot"],
  code("cutree(hc, k = 3)") + " gives the matching cluster memberships.", kind="r")

q("ST4-308", S, "In pvclust output, what does an AU value of 97 on a cluster mean?",
  ["the cluster is strongly supported by the data", "97% of the individuals belong to that cluster",
   "the cluster joins at a height of 97 on the tree", "the cluster is not supported, as 97 is above 5"], "A",
  [None, "it's about the support for the cluster, not its size", "AU is not a height", "AU is a percentage of support; ≥ 95 is usually taken as strong"],
  "AU (approximately unbiased) is a measure of support from multiscale bootstrap resampling. Values ≥ 95 are commonly highlighted (e.g. " + code("pvrect()") + ").", diff=3)

q("ST4-309", S, "On a dendrogram, what does the height where two branches join show?",
  ["the distance at which those clusters were merged", "the number of individuals in the merged cluster",
   "the bootstrap support for the merged cluster", "the order in which the rows were entered"], "A",
  [None, "the height is a distance", "the height doesn't measure support (that's pvclust's AU and BP)", "the order is set by the algorithm"],
  "Branches joining low down are very similar.", diff=1)

q("ST4-310", S, "Which linkage method tends to give long 'chained' clusters?",
  ["single", "complete", "average", "Ward"], "A",
  [None, "gives compact clusters", "intermediate", "gives compact, balanced clusters"],
  "Single linkage joins on the nearest pair, so clusters can grow by chaining.", diff=3)

# ================================================================== S4.4 Multiple regression and model selection
S = "S4.4"
YIELD = ('set.seed(23); n <- 40; rain <- round(runif(n, 300, 700)); nitro <- round(runif(n, 0, 120))\n'
         'temp <- round(rnorm(n, 18, 2), 1); soil <- round(runif(n, 5.5, 7.5), 1)\n'
         'yield <- round(1.5 + 0.006 * rain + 0.018 * nitro + rnorm(n, 0, 0.6), 2)\n'
         'farm <- data.frame(yield, rain, nitro, temp, soil); full <- lm(yield ~ rain + nitro + temp + soil, data = farm)')
out, v = R("ST4-401", YIELD, "summary(full)$coefficients",
           {"pt": 'summary(full)$coefficients["temp", 4]', "ps": 'summary(full)$coefficients["soil", 4]', "pn": 'summary(full)$coefficients["nitro", 4]',
            "bn": 'coef(full)["nitro"]'})
assert v["pt"] > 0.05 and v["ps"] > 0.05 and v["pn"] < 0.001, v
q("ST4-401", S, "Crop yield (t/ha) is modelled on rainfall, nitrogen, temperature and soil pH:" + rout(out, "summary(full)$coefficients") + "How should the nitro coefficient be interpreted?",
  ["each extra unit of nitrogen adds about " + f(v["bn"], 4) + " t/ha, holding the other variables constant",
   "nitrogen explains " + f(v["bn"] * 100, 1) + "% of the variation", "nitrogen has no effect", "yield is " + f(v["bn"], 4) + " when nitrogen is zero"], "A",
  [None, "a slope isn't a proportion of variance", "its p-value is tiny", "that confuses the slope with the intercept"],
  "In multiple regression each slope is a partial effect: the change in y per unit x with the others held fixed.", kind="r")

q("ST4-402", S, "In the yield model, temp and soil have large p-values. Under backward elimination, what happens next?",
  ["remove the least significant term (largest p), refit, and repeat", "remove both at once and stop", "remove rain", "keep all terms"], "A",
  [None, "remove one at a time, as p-values change", "rain is significant", "backward elimination removes non-significant terms"],
  "Removing one term changes the others' p-values, so terms are dropped one at a time.")

out2, v2 = R("ST4-403", YIELD + "\nm2 <- lm(yield ~ rain + nitro, data = farm)", "anova(m2, full)", {"p": "anova(m2, full)[2, 6]"})
assert v2["p"] > 0.05
q("ST4-403", S, "A reduced model is compared with the full model:" + rout(out2, "anova(m2, full)") + "What does this show?",
  ["dropping temp and soil doesn't significantly worsen the fit", "the full model fits significantly better than the reduced one",
   "temp and soil each have a significant effect on yield", "the two models can't be compared with an F test"], "A",
  [None, "p > 0.05", "p > 0.05 for the extra terms", "nested models can be compared with an F test"],
  "This F test compares nested models. A non-significant result favours the simpler model (parsimony).", kind="r")

out3, v3 = R("ST4-404", YIELD, 'step(full, direction = "backward", trace = 0)$call')
q("ST4-404", S, "Automatic selection by AIC:" + rout(out3, 'step(full, direction = "backward", trace = 0)$call') + "What has " + code("step()") + " done?",
  ["dropped terms whose removal lowered AIC, keeping rain and nitro", "added all interactions",
   "kept only terms with p < 0.001", "fitted a non-linear model"], "A",
  [None, "it's backward, so it only removes", "it uses AIC, not p-values", "the model is still linear"],
  "Backward stepwise removes one term at a time while that lowers AIC.", kind="r")

q("ST4-405", S, "What does an analysis of variance table from " + code("anova(lm(y ~ a + b + c))") + " give?",
  ["sequential (Type I) F tests: each term tested after those listed before it", "each term adjusted for all others",
   "only the overall F", "correlations"], "A",
  [None, "that's what summary()'s t-tests give", "it lists every term", "it partitions sums of squares"],
  "So with correlated predictors the order of terms in the formula matters.", kind="r", diff=3)

q("ST4-406", S, "Why is adjusted R² used to compare models with different numbers of predictors?",
  ["R² can't fall when a predictor is added", "adjusted R² is always the larger of the two",
   "R² can't be calculated with several predictors", "adjusted R² is the p-value of the model"], "A",
  [None, "it's smaller or equal", "it can", "it's a proportion of variance"],
  "R² never falls when a term is added, even a useless one. Adjusted R² penalises extra terms and only rises if a term improves the fit more than chance would.", diff=3)

q("ST4-407", S, "Two predictors are strongly correlated (r = 0.95). What problem does this cause in multiple regression?",
  ["multicollinearity: unstable coefficients with large standard errors", "heteroscedasticity", "non-normal residuals", "it improves the model"], "A",
  [None, "that's about residual spread", "that's about residuals", "it makes estimates unreliable"],
  "When predictors carry the same information, the model can't separate their effects.")

q("ST4-408", S, "Model A has 3 predictors and AIC 210.4; model B has 5 predictors and AIC 209.6. What can be concluded?",
  ["the simpler model A is reasonable, as ΔAIC < 2", "model B is clearly better, as its AIC is lower",
   "model A is clearly better, as its AIC is higher", "models with different predictors can't be compared by AIC"], "A",
  [None, "ΔAIC is only 0.8, which isn't a substantial difference", "higher AIC is worse", "AIC compares models fitted to the same data"],
  "A difference of less than about 2 is not substantial, so the extra two predictors aren't justified.", diff=3)

q("ST4-409", S, "In R, which formula fits yield on rain, nitro and their interaction?",
  [code("yield ~ rain * nitro"), code("yield ~ rain + nitro"), code("yield ~ rain:nitro"), code("yield ~ I(rain * nitro)")], "A",
  [None, "no interaction", "interaction only", "one product term and no main effects"],
  "* expands to main effects plus interaction.", kind="r")

q("ST4-410", S, "Why are simpler models preferred when the fit is similar (parsimony)?",
  ["unhelpful extra terms fit noise, so they predict new data worse", "simpler models always have a higher R², so they fit better",
   "each extra term raises the p-values of all the other terms", "complex models break the assumption of normal residuals"], "A",
  [None, "R² is lower or equal with fewer terms", "extra terms can raise or lower other p-values", "the number of terms doesn't decide normality"],
  "Overfitting: complex models describe the sample's quirks.", diff=1)
