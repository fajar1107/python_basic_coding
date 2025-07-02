# 6. For-Else with Break
# Check whether a number is prime:
# •	If a factor is found, print “Not prime” and break.
# •	If the loop completes without a break, the else block should print “Prime.”


number = int(input("Enter a number: "))

count = 0
for i in range(1,11):
    if(number>0):
        if(number % i == 0):
            count += 1
    else:
        print("Please enter a number greater than 0!")

if(count<3):
    print(number, "is a Prime Number")
else:
    print(number, "is Not a Prime Number")
