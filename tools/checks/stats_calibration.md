# Calibration for the statistics question bank

The Statistics tab is for a first-year undergraduate biology module on statistics with R: four computer practicals
on describing data and R basics; comparing means and correlation; non-parametric tests and regression; and multivariate
methods with multiple regression. The questions are original, use synthetic data, and show real R output (generated
by `tools/stats_r.py`).

Assessment: multiple choice. Students have a calculator but no formula sheet and no computer.

Difficulty scale:
- 1: recall, or a one-step reading of output (warm-up).
- 2: a typical exam MCQ: interpret R output correctly, choose the right test, or do a short calculation.
- 3: the harder end: a multi-step calculation, a subtle point of interpretation, or a distractor that traps a common misconception.

House conventions:
- R function names and arguments as in base R and the car, MASS, emmeans, rstatix, FSA, WRS2 and pvclust packages.
- Answer options are ordered numerically when they are numbers. The key letter is balanced automatically.
- Every numeric option is computed in Python from the intended mistake (`nv()`), never typed by hand.
