# 10. Sum Even and Odd Separately
# Iterate from 1–50. Sum even and odd numbers separately. Print both sums at the end.

oddSum = evenSum = 0
for i in range(1, 51):

    if(i%2==0):
        evenSum += i
    else:
        oddSum += i

print("Sum of even numbers:", evenSum)
print("Sum of odd numbers:", oddSum)