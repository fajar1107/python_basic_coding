# 11. Break When Condition Met in While Loop
# Write a while True loop that prompts for numbers. Stop when the user enters 999. Ignore negative numbers (skip them).


while True:
    num = int(input("Enter a number: "))
    if(num==999):
        break
    if(num<0):
        continue