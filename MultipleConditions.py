# 3. While Loop with Multiple Conditions
# Write a program to read numbers continuously until:
# •	The user enters a negative number or
# •	The sum of entered numbers exceeds 200
# Print the sum.


Sum = 0
numbers = []

print("\nEnter numbers, on each entry click enter:")
while True:
    num = int(input())

    if(num < 0):
        break

    if(Sum+num > 200):
        print("\nLimit exceeded! On adding", num, ", Sum will be", num+Sum, "which exceeds 200.")
        break

    Sum = Sum + num

    numbers.append(num)

print("Entered numbers are: ", end="")
for number in numbers:
    print(number, end=" ")
print("\nSum of numbers:", Sum)



