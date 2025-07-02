# 4. Counting Specific Conditions
# Count how many numbers between 1 and 500 are:
# •	Divisible by 7 but not by 5.
# Use a for loop with if-else.


count = 0
for i in range(1,501):
    if(i%7==0 and i%5!=0):
        count += 1
    else:
        continue
print("Total count of numbers between 1 and 500 which are divisible by 7 but not by 5:",count)