"""Topics for the Statistics and R tab: a university course in statistics with R for life scientists.

Sections follow the four computer practicals of the course, plus a short section on choosing and
interpreting tests, which draws on all four. Sub-topic ids (S1.1 ...) are what questions are tagged with.
"""

SECTIONS = [
    ("S1", "Describing data and R basics", [
        ("S1.1", "R basics: objects, vectors and indexing"),
        ("S1.2", "Scripts, loops and functions"),
        ("S1.3", "Types of data"),
        ("S1.4", "Averages and spread"),
        ("S1.5", "Standard error, z-scores and confidence intervals"),
        ("S1.6", "Probability and the binomial distribution"),
        ("S1.7", "The normal distribution and testing normality"),
        ("S1.8", "Transforming data"),
        ("S1.9", "Graphs in R"),
    ]),
    ("S2", "Comparing means and correlation", [
        ("S2.1", "t-tests"),
        ("S2.2", "Testing for equal variances"),
        ("S2.3", "One-way ANOVA"),
        ("S2.4", "Post-hoc tests"),
        ("S2.5", "Two-way ANOVA and interactions"),
        ("S2.6", "Correlation"),
    ]),
    ("S3", "Non-parametric tests and regression", [
        ("S3.1", "Binomial and sign tests"),
        ("S3.2", "Chi-squared and Fisher's exact tests"),
        ("S3.3", "Mann-Whitney U test"),
        ("S3.4", "Wilcoxon signed-rank test"),
        ("S3.5", "Kruskal-Wallis and Dunn tests"),
        ("S3.6", "Friedman test"),
        ("S3.7", "Simple linear regression"),
    ]),
    ("S4", "Multivariate methods and multiple regression", [
        ("S4.1", "Principal component analysis"),
        ("S4.2", "MANOVA and discriminant analysis"),
        ("S4.3", "Cluster analysis"),
        ("S4.4", "Multiple regression and model selection"),
    ]),
    ("S5", "Choosing and interpreting tests", [
        ("S5.1", "Hypotheses, p-values and errors"),
        ("S5.2", "Choosing the right test"),
    ]),
]


def as_json():
    return [{"id": s, "title": t, "subs": [{"id": i, "title": n} for i, n in subs]} for s, t, subs in SECTIONS]


def leaf_ids():
    return [i for _, _, subs in SECTIONS for i, _ in subs]
