# 1. Cumulative Sum with Break and Continue
# Write a program that iterates numbers from 1 to 100:
# •	If the number is divisible by 9, skip it (continue).
# •	If the cumulative sum exceeds 500, stop the loop (break).
# •	Otherwise, keep adding numbers to the sum and print the current sum after each iteration.

cumulativeSum = 0
for i in range(1,101):
    if (i%9==0):
        continue
    if (cumulativeSum > 500):
        break
    if (cumulativeSum+i < 500):
        cumulativeSum = cumulativeSum + i
        
print("Cumulative Sum from 1 to 100 without exceeding cumulative sum of 500 = ", cumulativeSum)