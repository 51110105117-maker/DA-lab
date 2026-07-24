# Apply Statistical Summary Functions in R

print("Name : pradeep chawda")
print("Enrollment No. 0863CS231119")

# Create a vector
x <- c(10, 20, 30, 40, 50, 20, 30, 40, 30, 25)

cat("===== SUMMARY =====")
print(summary(x))

cat("===== QUANTILES =====")
print(quantile(x))

cat("===== FREQUENCY TABLE =====")
print(table(x))