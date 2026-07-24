rm(list = ls())

x <- c(10, 20, 30, 40, 50, 20, 30, 40, 30, 25)

print(x)

cat("Mean =", mean(x), "\n")
cat("Median =", median(x), "\n")

mode_value <- names(which.max(table(x)))
cat("Mode =", mode_value, "\n")

cat("Standard Deviation =", sd(x), "\n")
cat("Variance =", var(x), "\n")

cat("Range =", min(x), "to", max(x), "\n")

