# 8. Sum of Digits Until Single Digit
# Read an integer and keep summing its digits until a single digit remains.
# Example:

# 987 → 9+8+7 = 24 → 2+4 = 6
# Print the final single digit.


num = int(input("Enter a number: "))

Sum = 0
while(num>9):

    while(num>0):
        curr = num%10
        Sum += curr
        num = num//10

    num = Sum
    Sum = 0

print(num)