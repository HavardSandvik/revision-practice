# Section S1: describing data and R basics (computer practical 1 and the lectures before it).
# Run by stats_questions.py in its namespace: q, n, R, rout, code, table, f are available.

# ================================================================== S1.1 R basics
S = "S1.1"
q("ST1-101", S, "In R, " + code("x <- c(4, 9, 2, 7, 5)") + ". What does " + code("x[2:4]") + " return?",
  [code("9 2 7"), code("4 9 2"), code("2 7 5"), code("9 7")], "A",
  [None, "took the first three elements", "took elements 3 to 5", "took only elements 2 and 4"],
  "Indexing starts at 1, and " + code("2:4") + " means elements 2, 3 and 4: 9, 2 and 7.", kind="r", diff=1)

q("ST1-102", S, "Which line stores the value 10 in an object called " + code("y") + "?",
  [code("y == 10"), code("10 <- y"), code("y <- 10"), code("y(10)")], "C",
  [code("==") + " tests whether y equals 10; it doesn't assign", "this tries to assign y to 10, which gives an error",
   None, "this calls a function called y"],
  code("<-") + " (\"gets\") assigns the value on its right to the name on its left. " + code("y = 10") + " also works.", kind="r", diff=1)

q("ST1-103", S, "What does R return for " + code("c(1, 2, 3, 4, 5, 6) * c(10, 100)") + "?",
  [code("10 20 30 40 50 60"), code("10 200 3 4 5 6"), code("10 200 30 400 50 600"), "an error, because the vectors have different lengths"], "C",
  ["multiplied everything by the first value only", "thought the shorter vector stops after two values",
   None, "R recycles the shorter vector rather than stopping"],
  "R recycles the shorter vector: the values are multiplied alternately by 10 and 100. It only warns when the longer length "
  "isn't a multiple of the shorter.", kind="r")

x = [3, 8, 6, 1, 9, 5]
n("ST1-104", S, "In R, " + code("x <- c(3, 8, 6, 1, 9, 5)") + ". What does " + code("sum(x > 5)") + " return?",
  [3, 4, 23, 32], sum(v > 5 for v in x), 0,
  [None, "counted 5 as greater than 5", "added the values greater than 5 instead of counting them", "added all the values"],
  code("x > 5") + " gives " + code("FALSE TRUE TRUE FALSE TRUE FALSE") + ". " + code("sum()") + " counts each TRUE as 1, so the answer is 3 (8, 6 and 9).",
  kind="r", wrongvals={2: 8 + 6 + 9, 3: sum(x), 1: sum(v >= 5 for v in x)})

q("ST1-105", S, "In R, " + code("x <- c(2, 7, 3, 7, 1)") + ". What does " + code("which(x == max(x))") + " return?",
  [code("7"), code("2"), code("2 4"), code("FALSE TRUE FALSE TRUE FALSE")], "C",
  ["gave the maximum value, not its positions", "stopped at the first position of the maximum", None,
   "that is " + code("x == max(x)") + " without " + code("which()")],
  code("which()") + " gives the positions (indices) where the condition is TRUE: elements 2 and 4 both equal the maximum, 7.", kind="r")

q("ST1-106", S, "In R, " + code("v <- c(5, 8, 1, 4)") + ". What does " + code("v[-2]") + " return?",
  [code("8"), code("5 1 4"), code("8 1 4"), code("5 8 1")], "B",
  ["kept element 2 instead of dropping it", None, "dropped the first element", "dropped the last element"],
  "A negative index drops that element: everything except the 2nd value.", kind="r")

q("ST1-107", S, "In R, " + code('v <- c(3, "a", 5)') + ". What does " + code("mode(v)") + " return?",
  [code('"numeric"'), code('"character"'), code('"logical"'), "an error, because the types are mixed"], "B",
  ["a vector holds one type only; the numbers have been changed", None, "there are no TRUE/FALSE values here",
   "R doesn't stop: it converts the values to a common type"],
  "A vector holds values of a single type. Mixing numbers with text makes R coerce the numbers to character strings, "
  "so " + code("v") + " is " + code('"3" "a" "5"') + ".", kind="r")

q("ST1-108", S, "A data frame " + code("dat") + ", read with " + code("read.table()") + ", has columns " + code("mass") + " and " + code("length") +
  ". It has not been attached. Which line gives the mean of " + code("mass") + "?",
  [code("mean(mass)"), code("mean(dat$mass)"), code("mean(dat, mass)"), code('mean("mass")')], "B",
  ["works only after attach(dat); otherwise R can't find an object called mass", None,
   "the second argument of mean() is not a column name", "this is the text \"mass\", not the column"],
  code("dat$mass") + " picks the column called mass out of the data frame " + code("dat") + ".", kind="r")

q("ST1-109", S, "R prints a vector of 25 values over two lines. The second line begins with " + code("[13]") + ". What does " + code("[13]") + " mean?",
  ["the first value on that line is the 13th element of the vector", "there are 13 values on that line",
   "the vector has 13 distinct values", "the 13th value is missing"], "A",
  [None, "the number in brackets is a position, not a count", "it says nothing about distinct values",
   "missing values print as NA"],
  "The bracketed number at the start of each printed line is the index of the first element on that line.", kind="r", diff=1)

q("ST1-110", S, "What does " + code("header = TRUE") + " do in " + code('read.table("growth.txt", header = TRUE)') + "?",
  ["it treats the first row of the file as column names", "it prints the first few rows after reading",
   "it skips any row that contains text", "it attaches the columns so they can be used by name"], "A",
  [None, "that is what head() does", "rows aren't skipped; the first row becomes the names",
   "that is what attach() does"],
  "With " + code("header = TRUE") + " the first line supplies the variable names; without it, R would read the names as data.", kind="r", diff=1)

q("ST1-111", S, "A student runs:" + rout("", "x <- c(2, 4, 6)\ny <- x\ny[2] <- 10\nx").replace("+ ", "> ") + "What does R print?",
  [code("[1] 2 10 6"), code("[1] 2 4 6"), code("[1] 10"), "an error, because x was changed through y"], "B",
  ["changing y doesn't change x: y is a separate copy", None, "x is still the whole vector", "nothing is wrong with this code"],
  code("y <- x") + " makes a copy. Changing an element of " + code("y") + " leaves " + code("x") + " as it was.", kind="r", diff=3)

q("ST1-112", S, "A student installed the " + code("car") + " package last week. Today, in a new R session, " + code("leveneTest(growth ~ diet, data = d)") +
  " gives " + code('could not find function "leveneTest"') + ". What should they run first?",
  [code('install.packages("car")'), code("library(car)"), code("attach(d)"), code('setwd("car")')], "B",
  ["the package is already installed; it only needs loading", None,
   "attaching the data doesn't provide the function", "this changes the working directory"],
  "A package is installed once, but must be loaded with " + code("library()") + " in each new session before its functions can be used.", kind="r")

# ================================================================== S1.2 Scripts, loops and functions
S = "S1.2"
q("ST1-201", S, "What is the last value printed by " + code("for (i in 1:4) print(i * 2)") + "?",
  [code("[1] 4"), code("[1] 8"), code("[1] 2"), code("[1] 2 4 6 8")], "B",
  ["that's the last value of i, not i * 2", None, "that's the first value printed",
   "a loop prints one value per pass, on separate lines"],
  "The loop runs with i = 1, 2, 3, 4 and prints 2, 4, 6, 8 on separate lines; the last is 8.", kind="r", diff=1)

n("ST1-202", S, "After running" + rout("", "f <- function(x) {\n  y <- x^2\n  return(y + 1)\n}", prompt=False) +
  "what does " + code("f(3)") + " return?", [7, 9, 10, 16], 3 ** 2 + 1, 0,
  ["calculated 2 × 3 + 1", "forgot the + 1", None, "calculated (x + 1)²"],
  "Inside the function y = 3² = 9 and it returns y + 1 = 10.", kind="r", wrongvals={0: 7, 1: 9, 3: 16})

n("ST1-203", S, "What is the value of " + code("total") + " after this code runs?" + rout("", "total <- 0\nfor (i in 1:5) {\n  total <- total + i\n}", prompt=False),
  [5, 10, 15, 120], sum(range(1, 6)), 0,
  ["gave the final value of i", "stopped at i = 4", None, "multiplied instead of adding"],
  "Each pass adds i to the running total: 1 + 2 + 3 + 4 + 5 = 15.", kind="r", wrongvals={0: 5, 1: 10, 3: 120})

q("ST1-204", S, "A student simulates coin tossing:" + rout("", "heads_count <- numeric(1000)\nfor (i in 1:1000) {\n  tosses <- sample(c(0, 1), size = 3, replace = TRUE)\n  heads_count[i] <- sum(tosses)\n}", prompt=False) +
  "What does " + code("heads_count") + " contain?",
  ["1000 values, each the number of heads (0 to 3) in one set of three tosses",
   "3000 zeros and ones, one per toss", "a single number: the total number of heads in all 1000 sets",
   "1000 values, each the proportion of heads in one set of three tosses"], "A",
  [None, "only the sum of each set is stored, not each toss", "each pass stores a value in position i, so there are 1000",
   "sum() counts the heads; it doesn't divide by 3"],
  "Each pass tosses three coins and stores the number of heads in position i, so the vector holds 1000 counts between 0 and 3.", kind="r")

q("ST1-205", S, "What happens if a student runs " + code("sample(c(0, 1), size = 3)") + " without " + code("replace = TRUE") + "?",
  ["an error, because R can't draw 3 values from 2 without replacement",
   "three independent 0/1 values, as with replace = TRUE", "the values 0 and 1 in a random order, then NA",
   "three copies of the same value"], "A",
  [None, "without replacement each value can be drawn only once", "R doesn't pad with NA; it stops with an error",
   "no value can be drawn twice without replacement"],
  "Sampling without replacement removes each value once drawn, so only 2 draws are possible: R gives "
  + code("cannot take a sample larger than the population when 'replace = FALSE'") + ". "
  + code("replace = TRUE") + " makes each toss independent.", kind="r")

q("ST1-206", S, "The object " + code("m") + " holds 4.2. Which line prints exactly " + code("Mean = 4.2") + ", with no " + code("[1]") + " and no quotation marks?",
  [code('cat("Mean =", m, "\\n")'), code('print("Mean =", m)'), code('paste("Mean =", m)'), code('print(c("Mean =", m))')], "A",
  [None, "print() shows [1] and quotes, and treats m as a digits setting", "paste() returns a string, which is printed with [1] and quotes",
   "this prints two strings with [1] and quotes"],
  code("cat()") + " writes its arguments separated by spaces, without the index or quotes that " + code("print()") + " adds. "
  + code('"\\n"') + " ends the line.", kind="r")

q("ST1-207", S, "Why does this line give an error?" + rout("", "double_it <- function(x) { result <- x * 2 return(result) }"),
  ["two statements are on one line without a semicolon between them", "functions can't be written on one line",
   code("return()") + " can't be used inside braces", code("result") + " must be defined before the function"], "A",
  [None, "one line is fine if statements are separated with ;", "return() is normal inside a function body",
   "result is created inside the function when it runs"],
  "Inside braces, statements must be separated by a new line or a semicolon: " + code("{ result <- x * 2; return(result) }") + " works.", kind="r")

n("ST1-208", S, "A function is defined as " + code("g <- function(n = 3, p = 0.5) n * p * (1 - p)") + ". What does " + code("g(p = 0.2)") + " return?",
  [0.16, 0.48, 0.6, 0.75], 3 * 0.2 * 0.8, 2,
  ["forgot that n takes its default of 3", None, "missed the (1 − p) factor", "used the default p = 0.5 instead of 0.2"],
  "n keeps its default, 3, and p is set to 0.2: 3 × 0.2 × 0.8 = 0.48 (the variance of a binomial distribution).",
  kind="r", diff=3, wrongvals={0: 0.2 * 0.8, 2: 3 * 0.2, 3: 3 * 0.25})

q("ST1-209", S, "In an R script, what does R do with the line " + code("# Step 2: sum the ranks") + "?",
  ["ignores it, because it is a comment", "prints it to the console", "stores it as a character object",
   "gives an error, because it isn't R code"], "A",
  [None, "comments aren't printed", "it isn't assigned to anything", "lines starting with # are allowed: they are comments"],
  "Everything after # on a line is a comment and is not run. Comments are used for notes and headings in scripts.", kind="r", diff=1)

q("ST1-210", S, "Why is it better to write commands in a script than to type them straight into the console?",
  ["the whole analysis can be saved, rerun and checked exactly later",
   "commands in a script run faster", "a script doesn't need packages to be loaded",
   "a script never gives error messages"], "A",
  [None, "speed is the same", "packages still need library()", "scripts give errors just like the console"],
  "A script is a saved record of every command, so the analysis can be repeated exactly and corrected without retyping.", kind="r", diff=1)

out, v = R("ST1-211", "x <- c(1, 2, 1, 3, 1)", "table(factor(x, levels = 0:3))")
q("ST1-211", S, "In R, " + code("x <- c(1, 2, 1, 3, 1)") + ". What does " + code("table(factor(x, levels = 0:3))") + " show?",
  ["counts 0, 3, 1, 1 for the values 0, 1, 2, 3", "counts 3, 1, 1 for the values 1, 2, 3 only",
   "the values 1, 2, 1, 3, 1 relabelled as levels 0 to 3", "counts 1, 1, 1, 1 for the values 0, 1, 2, 3"], "A",
  [None, "that is table(x): the factor levels make 0 appear with a count of 0",
   "table() counts values; it doesn't relabel them", "counted each level once instead of counting occurrences"],
  "Setting the levels to 0:3 makes the table include every possible outcome, even 0, which never occurs:" + rout(out), kind="r", diff=3)

# ================================================================== S1.3 Types of data
S = "S1.3"
q("ST1-301", S, "The number of eggs in each of 40 nests is recorded. What type of variable is this?",
  ["continuous", "discrete", "categorical", "ranked"], "B",
  ["a count can only take whole numbers", None, "the values are numbers on a meaningful scale", "the values are counts, not ordered categories"],
  "A count can take only whole numbers (no 2.5 eggs), but 4 eggs is still twice 2: it is discrete.", diff=1)

q("ST1-302", S, "The flower colour of each plant (white, pink or purple) is recorded. What type of variable is this?",
  ["categorical", "discrete", "ranked", "continuous"], "A",
  [None, "the values are categories, not counts", "the colours have no natural order", "the values aren't measurements"],
  "The value is a non-numerical category, so the variable is categorical.", diff=1)

q("ST1-303", S, "The body mass of each mouse is measured with a balance. What type of variable is this?",
  ["discrete", "categorical", "continuous", "ranked"], "C",
  ["mass can take any value in a range", "mass is a number on a meaningful scale", None, "mass is measured, not ranked"],
  "Mass can take any value within a range, limited only by the precision of the balance: it is continuous.", diff=1)

q("ST1-304", S, "Patients rate their pain on a scale from 1 (none) to 5 (severe). What type of variable is this?",
  ["continuous", "discrete", "ranked", "categorical with no order"], "C",
  ["only five values are possible", "a score of 4 isn't necessarily twice as much pain as 2", None, "the categories have a clear order"],
  "The categories are ordered, and numbers are assigned, but 4 isn't necessarily twice 2: it is a ranked (ordinal) variable.")

q("ST1-305", S, "Which statement about a ranked variable is correct?",
  ["its categories have an order, but differences between the numbers assigned may not be meaningful",
   "its values can take any number in a range", "its categories have no natural order",
   "a value of 4 represents twice as much as a value of 2"], "A",
  [None, "that describes a continuous variable", "that describes an unordered categorical variable", "that is true of discrete counts, not ranks"],
  "A ranked variable is a categorical variable whose categories imply an order; 4 is not necessarily twice 2.")

q("ST1-306", S, "Students score their stress on a 1–7 scale. Which is the most appropriate summary of the typical score?",
  ["the median", "the mean", "the standard deviation", "the mean ± standard error"], "A",
  [None, "a mean treats the gaps between scores as equal", "that is a measure of spread", "this also treats the scale as equally spaced"],
  "The scores are ranked: their order is meaningful but the gaps between them may not be, so the median is the appropriate average.")

q("ST1-307", S, "Which graph suits the number of front doors of each colour on a street?",
  ["a histogram", "a bar chart", "a scatterplot", "a normal Q–Q plot"], "B",
  ["a histogram needs a continuous or interval axis", None, "a scatterplot needs two numerical variables",
   "a Q–Q plot checks a numerical variable against the normal distribution"],
  "Colour is categorical, so each category gets its own separate bar. A histogram's x-axis must be continuous.")

q("ST1-308", S, "A researcher codes habitat as 1 = woodland, 2 = grassland and 3 = wetland and reports a mean habitat of 1.9. What is wrong?",
  ["habitat is categorical, so a mean of the codes is meaningless", "the median should have been used, as the data are ranked",
   "the mean should be rounded to 2", "the codes should start at 0"], "A",
  [None, "the habitats have no natural order, so they aren't ranked", "rounding doesn't make it meaningful",
   "the choice of codes is arbitrary, which is the problem"],
  "The numbers are only labels for unordered categories. Any other coding would give a different 'mean'; report counts or proportions instead.")

q("ST1-309", S, "Wing length is measured to the nearest millimetre, so every value recorded is a whole number. What type of variable is wing length?",
  ["discrete, because the recorded values are whole numbers", "continuous, because wing length can take any value and is only limited by measurement",
   "ranked, because the values can be put in order", "categorical, because each value is a separate class"], "B",
  ["rounding is a limit of the ruler, not of wing length", None, "any numbers can be ordered; that doesn't make them ranks",
   "the values are measurements on a meaningful scale"],
  "A continuous variable can take any value in a range, limited only by our ability to measure it. Rounding to the nearest mm doesn't change that.", diff=3)

q("ST1-310", S, "Which of these is a discrete variable?",
  ["the number of leaves on a seedling", "the height of a seedling", "the species of a seedling", "the time taken for a seed to germinate"], "A",
  [None, "height is continuous", "species is categorical", "time is continuous"],
  "A count of leaves takes only whole-number values, and the scale is meaningful (6 leaves is twice 3).", diff=1)

# ================================================================== S1.4 Averages and spread
S = "S1.4"
n("ST1-401", S, "Five students report the hours of TV they watched last week: 4, 6, 9, 9, 42. What is the mean?",
  [9, 14, 17.5, 23], (4 + 6 + 9 + 9 + 42) / 5, 1,
  ["gave the median (and the mode)", None, "divided by 4 instead of 5", "took halfway between the smallest and largest values"],
  "Mean = (4 + 6 + 9 + 9 + 42) / 5 = 70 / 5 = 14. The one large value pulls the mean well above the median of 9.",
  diff=1, wrongvals={0: 9, 2: 70 / 4, 3: (4 + 42) / 2}, fmt=lambda v: f"{v:g}")

nv("ST1-402", S, "Find the median of 6, 2, 9, 4.",
   [(4, "took the second value after sorting"), (5, None), (5.25, "gave the mean"), (5.5, "averaged the middle two values without sorting first (2 and 9)")], 5, 2,
   "Sorted: 2, 4, 6, 9. With an even number of values the median is the mean of the middle two: (4 + 6) / 2 = 5.",
   diff=1, fmt=lambda v: f"{v:g}")
import math as _m
d = [2, 4, 4, 6, 9]; m = sum(d) / 5; ss = sum((x - m) ** 2 for x in d)
n("ST1-403", S, "Find the sample variance \\(s^2\\) of 2, 4, 4, 6, 9.",
  [2.6458, 5.6, 7.0, 28.0], ss / 4, 1,
  ["gave the standard deviation", "divided by n instead of n − 1", None, "forgot to divide the sum of squares"],
  "Mean = 25/5 = 5. Squared deviations: 9, 1, 1, 1, 16, which sum to 28. \\(s^2 = 28/(n-1) = 28/4 = 7.0\\).",
  wrongvals={0: _m.sqrt(7), 1: ss / 5, 3: ss})

d = [10, 12, 14]
n("ST1-404", S, "Find the sample standard deviation \\(s\\) of 10, 12, 14.",
  [1.63, 2.0, 2.83, 4.0], _m.sqrt(8 / 2), 2,
  ["divided by n instead of n − 1", None, "took the square root of the sum of squares without dividing", "gave the variance"],
  "Mean 12; squared deviations 4, 0, 4, total 8. \\(s^2 = 8/2 = 4\\), so \\(s = 2.00\\).",
  wrongvals={0: _m.sqrt(8 / 3), 2: _m.sqrt(8), 3: 4.0})

q("ST1-405", S, "In the data 3, 5, 7, 7, 38, the value 38 is corrected to 342. What happens to the mean, median and mode?",
  ["the mean increases; the median and mode are unchanged", "all three increase",
   "the mean and median increase; the mode is unchanged", "none of them changes, as only one value changed"], "A",
  [None, "the middle value and the most common value are still 7", "the median depends only on the middle value, still 7",
   "the mean uses every value, so it changes"],
  "The mean rises from 12 to 72.8. The median and mode are still 7: they aren't sensitive to an extreme value.")

n("ST1-406", S, "Using the method of splitting at the median (with the median included in both halves when n is odd), find the interquartile range of 1, 3, 4, 6, 8, 9, 12.",
  [5, 6, 8.5, 11], 8.5 - 3.5, 1,
  [None, "left the median out of both halves", "gave the upper quartile, not the IQR", "gave the range"],
  "Median 6. Lower half 1, 3, 4, 6: Q1 = 3.5. Upper half 6, 8, 9, 12: Q3 = 8.5. IQR = 8.5 − 3.5 = 5.",
  wrongvals={1: 9 - 3, 2: 8.5, 3: 11}, fmt=lambda v: f"{v:g}")

q("ST1-407", S, "A box plot is drawn for data with lower quartile 20, median 25 and upper quartile 30. Which of these values would be drawn as an individual outlier?",
  ["6", "32", "44", "47"], "D",
  ["the lower limit is 20 − 15 = 5, so 6 is within it", "values just beyond the box are within the whiskers",
   "measured 1.5 × IQR from the median (25 + 15 = 40)", None],
  "IQR = 10, so points more than 1.5 × 10 = 15 beyond the box are outliers: below 5 or above 45. Only 47 is outside.", ordered=True)

q("ST1-408", S, "One value in a sample is recorded 100 times too large by mistake. Which measure of spread is least affected?",
  ["the standard deviation", "the variance", "the range", "the median absolute deviation (MAD)"], "D",
  ["every value contributes its squared distance from the mean", "squaring makes the extreme value dominate",
   "the range depends directly on the extreme value", None],
  "The MAD is the median of the absolute deviations from the median, so a single extreme value barely changes it. "
  "The IQR is also resistant; the SD, variance and range are not.")

out, v = R("ST1-409", "set.seed(4); mass <- round(rgamma(30, shape = 4, rate = 0.25), 1)", "summary(mass)")
sv = summary_vals(out); iqr = sv["q3"] - sv["q1"]
nv("ST1-409", S, "The masses (g) of 30 frogs are summarised in R:" + rout(out, "summary(mass)") + "What is the interquartile range?",
   [(iqr, None), (sv["q3"] - sv["med"], "subtracted the median from the upper quartile"), (sv["max"] - sv["min"], "gave the range"),
    (sv["q3"], "gave the upper quartile")], iqr, 2,
   "IQR = 3rd Qu. − 1st Qu. = " + f(sv["q3"], 2) + " − " + f(sv["q1"], 2) + " = " + f(iqr, 2) + " g.", kind="r")

out, v = R("ST1-410", "set.seed(11); x <- round(rexp(40, 1/12), 1)", "summary(x)", {"me": "mean(x)", "md": "median(x)"})
assert v["me"] > v["md"] * 1.2
q("ST1-410", S, "The time (s) that 40 woodlice took to find shelter is summarised in R:" + rout(out, "summary(x)") +
  "What does the summary suggest about the shape of the distribution?",
  ["it is skewed to the right (a long upper tail)", "it is skewed to the left (a long lower tail)",
   "it is symmetrical", "it is bimodal"], "A",
  [None, "a long lower tail would pull the mean below the median", "the mean is well above the median",
   "a five-number summary can't show two peaks"],
  "The mean is well above the median, and the maximum is much further above the 3rd quartile than the minimum is below the 1st: "
  "a few long times pull the mean up. This is right (positive) skew.", diff=3)

q("ST1-411", S, "Every value in a sample has 10 added to it. What happens to the mean and the standard deviation?",
  ["the mean increases by 10; the standard deviation is unchanged", "both increase by 10",
   "the mean increases by 10; the standard deviation increases by \\(\\sqrt{10}\\)", "neither changes"], "A",
  [None, "the spread about the mean hasn't changed", "adding a constant doesn't change any deviation from the mean",
   "every value is larger, so the mean is too"],
  "Each value and the mean both move up by 10, so each deviation from the mean, and so the SD, is the same.")

# ================================================================== S1.5 Standard error, z-scores and confidence intervals
S = "S1.5"
n("ST1-501", S, "A sample of 36 seedlings has standard deviation 12 mm. What is the standard error of the mean?",
  [0.33, 2.0, 4.0, 12.0], 12 / 6, 2,
  ["divided by n instead of \\(\\sqrt{n}\\)", None, "divided the variance by n", "gave the standard deviation"],
  "SE = s / √n = 12 / √36 = 12 / 6 = 2.0 mm.", diff=1, wrongvals={0: 12 / 36, 2: 144 / 36, 3: 12})

q("ST1-502", S, "As the sample size increases, what happens to the standard deviation and the standard error of the mean?",
  ["the SE tends to decrease; the SD doesn't change systematically", "both decrease",
   "the SD decreases; the SE doesn't change systematically", "both increase"], "A",
  [None, "the SD estimates the spread of the population, which doesn't shrink with more data",
   "it's the other way round", "neither grows with sample size"],
  "SE = s/√n falls as n grows: the mean is estimated more precisely. The SD describes variation among individuals, "
  "which doesn't systematically change with sample size.")

q("ST1-503", S, "Leaf lengths have mean 50 mm and standard deviation 8 mm. What is the z-score of a leaf 38 mm long?",
  ["−12", "−1.5", "−0.67", "1.5"], "B",
  ["gave the difference without dividing by the SD", None, "divided the SD by the difference", "lost the sign: the leaf is below the mean"],
  "z = (38 − 50) / 8 = −1.5: one and a half standard deviations below the mean.", ordered=True)

q("ST1-504", S, "A large sample has mean 24.0, standard deviation 5.0 and n = 100. Which is an approximate 95% confidence interval for the population mean?",
  ["23.0 to 25.0", "23.5 to 24.5", "14.2 to 33.8", "23.9 to 24.1"], "A",
  [None, "used ± 1 SE instead of ± 1.96 SE", "used the SD instead of the SE", "divided the SD by n instead of √n"],
  "SE = 5.0/√100 = 0.5. 95% CI ≈ mean ± 1.96 × SE = 24.0 ± 0.98, about 23.0 to 25.0.", ordered=True)

q("ST1-505", S, "A 95% confidence interval for a mean is 12.1 to 14.7. Which statement is the correct interpretation?",
  ["if the study were repeated many times, about 95% of intervals made this way would contain the true mean",
   "there is a 95% probability that the true mean lies between 12.1 and 14.7",
   "95% of the individual values lie between 12.1 and 14.7",
   "the sample mean has a 95% chance of being between 12.1 and 14.7"], "A",
  [None, "the true mean is fixed: this particular interval either contains it or doesn't",
   "the interval is for the mean, not for individual values", "the sample mean is known exactly; it's the middle of the interval"],
  "The 95% describes the method: about 95% of intervals calculated this way from repeated samples would contain the true value.", diff=3)

q("ST1-506", S, "Adult heights in a population are roughly normal, with mean 170 cm and standard deviation 10 cm. About what percentage are between 150 cm and 190 cm?",
  ["50%", "68%", "95%", "99.7%"], "C",
  ["that's the proportion above or below the mean", "that's within one SD (160 to 180 cm)", None, "that's within three SDs"],
  "150 and 190 cm are two SDs either side of the mean, and about 95% of values in a normal distribution lie within two SDs.", ordered=True)

q("ST1-507", S, "Which R expression gives the standard error of the mean of a vector " + code("x") + " with no missing values?",
  [code("sd(x) / sqrt(length(x))"), code("sd(x) / length(x)"), code("var(x) / sqrt(length(x))"), code("sqrt(sd(x)) / length(x)")], "A",
  [None, "divided by n instead of √n", "used the variance instead of the SD", "took the square root of the wrong thing"],
  "SE = s / √n: " + code("sd(x)") + " divided by the square root of the number of values, " + code("length(x)") + ".", kind="r")

q("ST1-508", S, "A pilot study gives a standard error of 4 g. Roughly how many times larger must the sample be to halve the standard error, assuming the SD stays about the same?",
  ["2 times", "4 times", "8 times", "16 times"], "B",
  ["SE depends on √n, not n", None, "doubling n twice more isn't needed", "that would quarter the SE"],
  "SE = s/√n, so halving SE needs √n to double, which means n must be 4 times larger.", diff=3, ordered=True)

q("ST1-509", S, "Seed A has mass 12 g in a species with mean 10 g and SD 1 g. Seed B has mass 30 g in a species with mean 25 g and SD 4 g. Which seed is more unusually heavy for its species?",
  ["seed A, with z = 2.0", "seed B, with z = 1.25", "seed B, because it is 5 g above its mean", "they are equally unusual"], "A",
  [None, "z for A is larger", "the raw difference ignores the spread of each species", "the z-scores differ"],
  "z(A) = (12 − 10)/1 = 2.0; z(B) = (30 − 25)/4 = 1.25. A is further from its mean in SD units.", diff=3)

q("ST1-510", S, "Which statement about the standard deviation (SD) and standard error (SE) is correct?",
  ["the SD describes variation among individual observations; the SE describes the precision of the sample mean",
   "the SE describes variation among individual observations; the SD describes the precision of the mean",
   "the SE is always larger than the SD", "the SD and SE are two names for the same quantity"], "A",
  [None, "it's the other way round", "SE = SD/√n, so it's smaller whenever n > 1", "they differ by a factor of √n"],
  "The SD measures spread among observations. The SE = SD/√n estimates the SD of the sampling distribution of the mean.")

q("ST1-511", S, "For a normal distribution, about what percentage of values are more than one standard deviation above the mean?",
  ["16%", "32%", "34%", "68%"], "A",
  [None, "that's the total in both tails", "that's between the mean and +1 SD", "that's within ±1 SD"],
  "About 68% lie within ±1 SD, leaving 32% in the two tails; by symmetry about 16% are above +1 SD.", diff=3, ordered=True)

# ================================================================== S1.6 Probability and the binomial distribution
S = "S1.6"
nv("ST1-601", S, "Two Aa parents have two offspring. Each offspring is aa with probability 0.25, independently. What is the probability that exactly one of the two offspring is aa?",
   [(2 * 0.25 * 0.75, None), (0.25 * 0.75, "counted only one order (first aa, second not)"), (0.25, "gave P(aa) for a single offspring"),
    (1 - 0.75 ** 2, "gave the probability of at least one aa")], 2 * 0.25 * 0.75, 4,
   "Two orders (aa then not, not then aa), each 0.25 × 0.75: 2 × 0.1875 = 0.375.", fmt=lambda v: f"{v:g}")

q("ST1-602", S, "Three fair coins are tossed. What is the probability that all three are heads?",
  ["0.125", "0.167", "0.333", "0.5"], "A",
  [None, "divided by 6 instead of 8", "treated it as one of 3 outcomes", "gave the probability for one coin"],
  "Multiply the independent probabilities: 0.5 × 0.5 × 0.5 = 0.125.", diff=1, ordered=True)

n("ST1-603", S, "Four fair coins are tossed. What is the probability of exactly two heads?",
  [0.0625, 0.25, 0.375, 0.5], comb(4, 2) * 0.5 ** 4, 4,
  ["the probability of one particular order, e.g. HHTT", "used 4 arrangements instead of 6", None, "assumed half of the outcomes"],
  "There are \\(\\binom{4}{2} = 6\\) orders, each with probability \\(0.5^4 = 0.0625\\): 6 × 0.0625 = 0.375.",
  wrongvals={0: 0.5 ** 4, 1: 4 * 0.5 ** 4}, fmt=lambda v: f"{v:g}")

q("ST1-604", S, "Which of these would not give a binomial number of successes?",
  ["drawing 5 cards from a pack without replacement and counting hearts", "tossing a coin 20 times and counting heads",
   "testing 50 seeds that germinate independently with probability 0.8 and counting those that germinate",
   "rolling a die 10 times and counting sixes"], "A",
  [None, "two outcomes, fixed p, independent tosses", "two outcomes, fixed p, independent trials", "two outcomes (six or not), fixed p, independent rolls"],
  "Without replacement, the probability of a heart changes after each card and the draws aren't independent, so it isn't binomial.")

n("ST1-605", S, "Each seed germinates with probability 0.8, independently. If 5 seeds are planted, what is the probability that all 5 germinate?",
  [0.00032, 0.32768, 0.4096, 0.8], 0.8 ** 5, 5,
  ["calculated 0.2⁵, the probability that none germinate", None, "found the probability of exactly 4 germinating", "gave the probability for one seed"],
  "\\(0.8^5 = 0.328\\).", wrongvals={0: 0.2 ** 5, 2: 5 * 0.8 ** 4 * 0.2}, fmt=lambda v: f"{v:.3g}")

n("ST1-606", S, "A binomial variable has n = 20 trials with p = 0.3. What is its variance?",
  [0.21, 2.05, 4.2, 6.0], 20 * 0.3 * 0.7, 2,
  ["gave p(1 − p) without multiplying by n", "gave the standard deviation", None, "gave the mean, np"],
  "Variance = np(1 − p) = 20 × 0.3 × 0.7 = 4.2. The mean is np = 6.", wrongvals={0: 0.21, 1: _m.sqrt(4.2), 3: 6.0})

n("ST1-607", S, "In a population, 20% of beetles carry a mite, independently. Three beetles are sampled. What is the probability that at least one carries a mite?",
  [0.008, 0.384, 0.488, 0.6], 1 - 0.8 ** 3, 3,
  ["found the probability that all three carry one", "found the probability of exactly one", None, "added 0.2 three times"],
  "P(at least one) = 1 − P(none) = 1 − 0.8³ = 1 − 0.512 = 0.488.", diff=3,
  wrongvals={0: 0.2 ** 3, 1: 3 * 0.2 * 0.8 ** 2, 3: 0.6})

out, v = R("ST1-608", "set.seed(3)\nheads_count <- numeric(10000)\nfor (i in 1:10000) heads_count[i] <- sum(sample(c(0, 1), size = 3, replace = TRUE))", "table(heads_count)")
q("ST1-608", S, "A student simulates 10 000 sets of three fair coin tosses and tabulates the number of heads in each set:" + rout(out, "table(heads_count)") +
  "Which statement best explains why the counts aren't exactly 1250, 3750, 3750 and 1250?",
  ["random sampling variation: with more simulated sets the proportions would get closer to 1/8, 3/8, 3/8, 1/8",
   "the coins in the simulation are not fair", "the simulation counts tails, not heads", "the binomial distribution only applies to large numbers of coins"], "A",
  [None, "sample(c(0, 1)) picks each value with probability 0.5", "sum() adds the 1s, which are heads",
   "it applies for any number of trials"],
  "The expected counts are 10 000 × (1/8, 3/8, 3/8, 1/8). A simulation is a random sample, so counts vary around these; "
  "the empirical distribution approaches the theoretical one as the number of simulated sets grows.", kind="r")

n("ST1-609", S, "A fair die is rolled 4 times. What is the probability of exactly one six?",
  [(1 / 6) * (5 / 6) ** 3, 4 * (1 / 6) * (5 / 6) ** 3, 1 - (5 / 6) ** 4, 4 / 6], 4 * (1 / 6) * (5 / 6) ** 3, 3,
  ["left out the 4 orders", None, "found the probability of at least one six", "multiplied 4 by 1/6"],
  "P = \\(\\binom{4}{1}(1/6)(5/6)^3 = 4 × 0.1667 × 0.5787 = 0.386\\).", diff=3,
  wrongvals={0: (1 / 6) * (5 / 6) ** 3, 2: 1 - (5 / 6) ** 4, 3: 4 / 6})

n("ST1-610", S, "In how many different orders can 2 successes occur in 6 trials?",
  [12, 15, 30, 36], comb(6, 2), 0,
  ["multiplied 6 by 2", None, "counted ordered pairs, so each order was counted twice", "squared 6"],
  "\\(\\binom{6}{2} = \\dfrac{6!}{2!\\,4!} = 15\\).", wrongvals={0: 12, 2: 30, 3: 36})

q("ST1-611", S, "As the number of trials n in a binomial distribution becomes large (with p not close to 0 or 1), what happens to its shape?",
  ["it becomes well approximated by a normal distribution", "it becomes uniform", "it becomes increasingly skewed",
   "it becomes continuous, so the probability of any whole number is zero"], "A",
  [None, "probabilities still peak near np", "skew decreases as n grows", "it stays discrete; only its shape is approximated by a continuous curve"],
  "The binomial stays discrete but its histogram approaches the bell shape of a normal distribution: an example of the central limit theorem.", diff=1)

# ================================================================== S1.7 The normal distribution and testing normality
S = "S1.7"
q("ST1-701", S, "Which of these is not a property of a normal distribution?",
  ["its tails meet the horizontal axis at about three standard deviations from the mean", "it is symmetrical about the mean",
   "its mean, median and mode are equal", "it is bell-shaped"], "A",
  [None, "this is a property", "this is a property", "this is a property"],
  "The tails approach the axis but never touch it. The other three statements are properties of every normal distribution.", diff=1)

q("ST1-702", S, "What is the null hypothesis of a Shapiro-Wilk test?",
  ["the sample comes from a normally distributed population", "the sample does not come from a normal population",
   "the sample mean is zero", "the sample variances are equal"], "A",
  [None, "that's the alternative", "it tests the shape of the distribution, not the mean", "that is tested by Levene's or an F test"],
  "Shapiro-Wilk's null is normality; a small p-value is evidence against it.", diff=1)

out, v = R("ST1-703", "set.seed(3); counts <- rpois(25, 1.6) + rbinom(25, 1, 0.2) * 6", "shapiro.test(counts)", {"p": "shapiro.test(counts)$p.value"})
assert v["p"] < 0.01
q("ST1-703", S, "The numbers of offspring of 25 pairs of birds are tested in R:" + rout(out) + "What should be concluded at the 5% level?",
  ["reject the null hypothesis: there is evidence that the counts are not normally distributed",
   "do not reject the null hypothesis: the counts can be treated as normally distributed",
   "reject the null hypothesis: the test shows the counts follow a Poisson distribution",
   "do not reject the null hypothesis: W = 0.79 is close enough to 1 to accept normality"], "A",
  [None, "a small p-value is evidence against normality", "the test only assesses normality; it can't identify another distribution",
   "the decision uses the p-value, which is very small"],
  "p < 0.05, so reject the null hypothesis of normality. A non-parametric test or a transformation may be needed.", kind="r")

out, v = R("ST1-704", "set.seed(8); wing <- round(rnorm(18, 42, 3), 1)", "shapiro.test(wing)", {"p": "shapiro.test(wing)$p.value"})
assert v["p"] > 0.2
q("ST1-704", S, "Wing lengths of 18 butterflies are tested:" + rout(out) + "What does the p-value mean?",
  ["if the population were normal, a W this low or lower would occur with probability " + f(v["p"], 2),
   "the probability that the population of wing lengths is normal is " + f(v["p"], 2),
   "the probability that the population of wing lengths isn't normal is " + f(v["p"], 2),
   "the proportion of the wing lengths that aren't normally distributed is " + f(v["p"], 2)], "A",
  [None, "p is calculated assuming normality; it isn't the probability of H₀", "p isn't the probability of H₁ either",
   "normality describes the whole distribution, not individual values"],
  "A p-value is the probability of a test statistic at least this extreme if H₀ (normality) is true. Here it's large, so there's no evidence against normality.", kind="r")

q("ST1-705", S, "On a normal Q–Q plot, the points follow the line in the middle but rise well above it at the right-hand (upper) end. What does this suggest?",
  ["the data are skewed to the right (long upper tail)", "the data are skewed to the left (long lower tail)",
   "the data are normally distributed", "the sample is too small to tell anything"], "A",
  [None, "a long lower tail would show at the left-hand end", "systematic departure from the line suggests non-normality",
   "a clear systematic pattern is informative"],
  "The largest values are larger than a normal distribution would predict: a long upper tail, i.e. right (positive) skew.")

q("ST1-706", S, "For 4377 gene GC contents, R gives " + code("W = 0.99099, p-value = 4.518e-16") + " for a Shapiro-Wilk test, but the histogram looks almost perfectly bell-shaped. What is the best interpretation?",
  ["the departure from normality is real but probably too small to matter",
   "the data are far from normal, so only non-parametric tests can be used",
   "W is close to 1, so the tiny p-value must be an error in R's calculation",
   "the histogram must be misleading, so the data should be log-transformed"], "A",
  [None, "with thousands of values a tiny departure is significant; the plot shows it is small",
   "W near 1 and a tiny p are both expected with very large samples", "the histogram shows the shape; nothing suggests it misleads"],
  "With thousands of values even trivial departures from normality are significant. Judge the size of the departure from the histogram and Q–Q plot.", diff=3)

q("ST1-707", S, "In a two-way ANOVA, what should be checked for approximate normality?",
  ["the residuals from the fitted model", "the levels of each explanatory factor", "the response variable pooled over all groups", "the group means"], "A",
  [None, "factors are categories, not values that could be normal", "pooling groups with different means can look non-normal even when residuals are fine",
   "there are too few means to check"],
  "ANOVA assumes the residuals (observed minus fitted values) are approximately normal; check them with " + code("shapiro.test(residuals(model))") + " and a Q–Q plot.", diff=3)

q("ST1-708", S, "What does " + code("rnorm(100, 10, 15)") + " produce?",
  ["100 random values from a normal distribution with mean 10 and standard deviation 15",
   "100 random values from a normal distribution with mean 10 and variance 15",
   "100 random values between 10 and 15", "10 random values with mean 100 and SD 15"], "A",
  [None, "the third argument is the SD", "that would be runif(100, 10, 15)", "the first argument is the number of values"],
  code("rnorm(n, mean, sd)") + ": the number of values, then the mean, then the standard deviation.", kind="r")

q("ST1-709", S, "Which of these samples should look roughly straight on a normal Q–Q plot?",
  [code("rnorm(200, 50, 5)"), code("rexp(200, 1/10)"), code("runif(200, 0, 1)"), code("rpois(200, 0.5)")], "A",
  [None, "exponential data are strongly right-skewed", "uniform data have short, flat tails", "these are small counts, mostly 0 and 1"],
  "Only " + code("rnorm") + " draws from a normal distribution; the others depart from the line systematically.", kind="r")

q("ST1-710", S, "A Shapiro-Wilk test on just 8 values gives p = 0.31. Why should the Q–Q plot still be checked?",
  ["with so few values the test has little power to detect non-normality", "the p-value is too large to be valid",
   "Shapiro-Wilk can't be used with fewer than 30 values", "p = 0.31 shows the data are not normal"], "A",
  [None, "any p-value between 0 and 1 is valid", "it's commonly used with small samples", "p > 0.05 means no evidence against normality"],
  "Small samples give the test low power, so a non-significant result says little. A clearly curved Q–Q plot would still matter.", diff=3)

q("ST1-711", S, "What does " + code("qqline()") + " add to a normal Q–Q plot?",
  ["a reference line through the points' first and third quartiles", "the least-squares regression line of the points",
   "a line through the first and last points", "a 95% confidence band"], "A",
  [None, "it isn't a regression line", "it uses the quartiles, so extreme points don't control it", "it draws only one line"],
  code("qqline()") + " draws a reference line through the first and third quartiles. Systematic departures from it suggest non-normality.", kind="r")

# ================================================================== S1.8 Transforming data
S = "S1.8"
q("ST1-801", S, "What does " + code("log(100)") + " return in R?",
  [code("2"), code("4.60517"), code("10"), code("1e+02")], "B",
  ["that's log10(100): log() is the natural log", None, "that's the square root", "that's 100 itself in standard form"],
  "In R, " + code("log()") + " is the natural logarithm (base e): ln 100 = 4.605. Base 10 is " + code("log10()") + ".", kind="r", diff=1)

q("ST1-802", S, "Snail counts per quadrat include several zeros. Why are they transformed with " + code("log(x + 1)") + " rather than " + code("log(x)") + "?",
  ["log(0) is undefined (R gives −Inf), so 1 is added first", "adding 1 makes the data normal",
   "log(x) would reverse the order of the values", "adding 1 converts the counts to proportions"], "A",
  [None, "it just makes the transformation possible", "log keeps the order of positive values", "it doesn't"],
  "The log of zero is −∞. Adding 1 keeps zeros at log(1) = 0 and leaves the order of the values unchanged.")

q("ST1-803", S, "Percentage germination values lie between 2% and 98%, many close to the limits. Which transformation has traditionally been used before parametric analysis?",
  ["arcsine square root of the proportions", "log(x + 1)", "squaring the values", "reciprocal, 1/x"], "A",
  [None, "log is used for right-skewed positive data such as counts", "squaring makes skew worse", "not for bounded proportions"],
  "Percentages are bounded at 0 and 100, so they can't vary freely. The arcsine–square-root transformation of the proportions stretches the ends of the range.")

out1, v1 = R("ST1-804a", "set.seed(8); lice <- round(rlnorm(20, 2, 1.1))", "shapiro.test(lice)", {"p": "shapiro.test(lice)$p.value"})
out2, v2 = R("ST1-804b", "set.seed(8); lice <- round(rlnorm(20, 2, 1.1))", "shapiro.test(log(lice + 1))", {"p": "shapiro.test(log(lice+1))$p.value"})
assert v1["p"] < 0.01 and v2["p"] > 0.2
q("ST1-804", S, "Louse counts on 20 fish are tested before and after a log transformation:" + rout(out1) + rout(out2) +
  "Which is the best course of action for comparing the mean with another group by a t-test?",
  ["use the log-transformed data, which show no evidence of non-normality", "use the raw counts, as the first test is significant",
   "use neither: once data fail a normality test they can't be analysed", "use the raw counts, because transformation changes the answer"], "A",
  [None, "a significant Shapiro-Wilk result is evidence against normality", "a transformation or a non-parametric test are both options",
   "transforming to meet a test's assumptions is standard practice"],
  "The raw counts are clearly non-normal (p < 0.05); after log(x + 1) there's no evidence of non-normality, so a parametric test on the transformed data is reasonable.", kind="r")

q("ST1-805", S, "Body masses of mammal species range from 5 g to 4000 kg and are strongly right-skewed. Which transformation would most help?",
  ["log", "square", "arcsine square root", "subtracting the mean"], "A",
  [None, "squaring stretches the upper tail further", "that's for proportions", "centring doesn't change the shape"],
  "A log transformation pulls in a long upper tail, making strongly right-skewed positive data more symmetrical.")

q("ST1-806", S, "Neither a log nor an arcsine transformation makes a sample close to normal. What is the usual next step?",
  ["use a non-parametric (rank-based) test", "use the parametric test anyway, since the data were transformed",
   "remove values until the Shapiro-Wilk test is non-significant", "square the data instead"], "A",
  [None, "the assumptions still aren't met", "deleting data to pass a test is not acceptable", "this won't help skewed data"],
  "Some data can't be made approximately normal; then a non-parametric test such as Mann-Whitney or Kruskal-Wallis is the option.")

q("ST1-807", S, "Which R code applies the arcsine square-root transformation to proportions stored in " + code("p") + "?",
  [code("asin(sqrt(p))"), code("sqrt(asin(p))"), code("asin(p)^2"), code("acos(sqrt(p))")], "A",
  [None, "the square root is taken first, then the arcsine", "this squares instead of taking a square root", "this uses the arccosine"],
  "Take the square root of each proportion, then the arcsine: " + code("asin(sqrt(p))") + ".", kind="r")

q("ST1-808", S, "A student runs " + code("asin(sqrt(cover))") + " where " + code("cover") + " holds percentages such as 45 and 80. R returns " + code("NaN") + " with a warning. Why?",
  ["the values must be proportions between 0 and 1; the square roots of percentages are greater than 1",
   "asin() doesn't accept vectors", "the data contain zeros", "sqrt() can't take whole numbers"], "A",
  [None, "asin works element by element", "sqrt(0) = 0 and asin(0) = 0 are fine", "sqrt works on any non-negative number"],
  "The arcsine is only defined between −1 and 1. Convert first: " + code("asin(sqrt(cover / 100))") + ".", kind="r", diff=3)

q("ST1-809", S, "Data are log-transformed before a Mann-Whitney test. How does this change the result?",
  ["not at all, because the log keeps the order of the values and the test uses ranks", "it makes the test more powerful",
   "it changes the p-value because the means change", "the test can't be used on transformed data"], "A",
  [None, "ranks are unchanged, so nothing changes", "the test only uses ranks, which are unchanged", "rank tests can be used on any ordered data"],
  "A log transformation preserves order, so every rank, and therefore U and the p-value, are identical.", diff=3)

q("ST1-810", S, "In a regression of country population on area, a few huge countries dominate and the residuals fan out. Both variables are log-transformed. Why is this better?",
  ["it reduces the skew, so extreme points dominate less and the residual spread is more even",
   "it makes a significant result more likely, which is the main aim of transforming",
   "it means the residuals no longer need to be checked after the model is fitted",
   "it turns the regression into a correlation, which needs no assumptions"], "A",
  [None, "transformations are chosen to meet assumptions, not to get significance", "the residuals should still be checked", "regression and correlation are different analyses, and both have assumptions"],
  "Both variables are strongly right-skewed. Logging them makes their distributions more symmetrical and the residual variance more constant (less heteroscedastic).", diff=3)

# ================================================================== S1.9 Graphs in R
S = "S1.9"
q("ST1-901", S, "Which feature distinguishes a histogram from a bar chart?",
  ["the bars of a histogram touch, because the x-axis is a continuous scale", "a histogram's bars are always the same height",
   "a bar chart can only show percentages", "a histogram can only show categories"], "A",
  [None, "bar heights depend on the frequencies", "bar charts can show counts", "that describes a bar chart"],
  "A histogram shows frequencies along a continuous or interval axis, so its bars are contiguous. A bar chart has a separate bar per category.", diff=1)

q("ST1-902", S, "What does " + code("barplot(table(kids))") + " show, where " + code("kids") + " is the number of children in each of 25 families?",
  ["one bar for each number of children, showing how many families have that number", "one bar for each of the 25 families",
   "a histogram of the 25 values", "the proportion of families with each number of children"], "A",
  [None, "that's barplot(kids) without table()", "barplot draws separate bars per category", "that needs table(kids)/length(kids)"],
  code("table()") + " counts each value; " + code("barplot()") + " then draws one bar per value.", kind="r", diff=1)

q("ST1-903", S, "A histogram is drawn with bins of unequal width. What must be proportional to the number of observations in each bin?",
  ["the area of each bar", "the height of each bar", "the width of each bar", "the bin's midpoint"], "A",
  [None, "only with equal widths does height match frequency", "widths are set by the breaks", "midpoints are positions, not frequencies"],
  "In a histogram the areas represent frequencies. With unequal bins R plots densities, and forcing " + code("freq = TRUE") + " gives a warning that the areas are wrong.")

q("ST1-904", S, "What does " + code("boxplot(growth ~ diet, data = d)") + " draw?",
  ["a separate box plot of growth for each diet", "a single box plot of growth", "a box plot of diet against growth as a scatterplot",
   "a box plot of each diet's mean"], "A",
  [None, "the formula splits growth by diet", "boxplot doesn't draw scatterplots", "box plots show medians and quartiles"],
  "The formula " + code("y ~ group") + " splits the response by the grouping variable, giving one box per group side by side.", kind="r")

q("ST1-905", S, "Which command plots body mass on the y-axis against length on the x-axis?",
  [code("plot(length, mass)"), code("plot(mass, length)"), code("plot(x = mass, y = length)"), code("hist(length, mass)")], "A",
  [None, "the first argument goes on the x-axis", "this puts mass on the x-axis", "hist draws a histogram of one variable"],
  code("plot(x, y)") + " puts the first argument on the x-axis. A plot of 'mass against length' has mass on the y-axis.", kind="r")

q("ST1-906", S, "In " + code('plot(x, y, pch = 20, col = "red", xlab = "GC content")') + ", what does " + code("pch") + " set?",
  ["the symbol used for the points", "the size of the axis labels", "the colour of the points", "the title"], "A",
  [None, "that's cex or cex.lab", "that's col", "that's main"],
  code("pch") + " (plotting character) chooses the point symbol: 2 gives triangles, 4 crosses, 20 small solid circles.", kind="r", diff=1)

q("ST1-907", S, "R's stem-and-leaf plot says " + code("The decimal point is 1 digit(s) to the left of the |") + ". Which values does the row " + code("4 | 027") + " represent?",
  ["0.40, 0.42 and 0.47", "4.0, 4.2 and 4.7", "40, 42 and 47", "0.4, 0.027"], "A",
  [None, "the decimal point is one digit left of the bar, not at it", "that's with the point at the right of the leaves", "each leaf is a separate value"],
  "The stem 4 with the decimal point one place to its left is 0.4; each leaf adds the next digit: 0.40, 0.42, 0.47.", kind="r", diff=3)

q("ST1-908", S, "What do the heights in " + code("barplot(table(kids) / length(kids))") + " add up to?",
  ["1", "the number of families", "the total number of children", "100"], "A",
  [None, "that's without dividing by length(kids)", "it divides counts of families, not children", "these are proportions, not percentages"],
  "Each count is divided by the number of families, giving relative frequencies, which sum to 1.", kind="r")

q("ST1-909", S, "A data frame has 5 numeric columns. " + code("plot(df)") + " draws a matrix of scatterplots of every pair. How many different pairs of variables are shown?",
  ["5", "10", "20", "25"], "B",
  ["counted the variables, not the pairs", None, "counted each pair twice (above and below the diagonal)", "counted every cell, including the diagonal"],
  "There are \\(\\binom{5}{2} = 10\\) pairs. Each appears twice, mirrored either side of the diagonal.", kind="r", diff=3, ordered=True)

q("ST1-910", S, "What does " + code("hist(GC, breaks = 50)") + " do compared with " + code("hist(GC)") + "?",
  ["asks R for about 50 bins, so each bar covers a narrower range", "draws 50 separate histograms",
   "cuts off values above 50", "draws only the first 50 values"], "A",
  [None, "one histogram is drawn", "breaks sets bins, not limits", "all values are used"],
  code("breaks = 50") + " suggests about 50 bins; narrower bins mean fewer values in each, so the y-axis scale drops.", kind="r")
