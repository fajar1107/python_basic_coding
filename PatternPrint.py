# 2. Nested Loops with Break
# Use nested for loops to print a pattern:
# *
# * *
# * * *
# * * * *
# Stop printing further rows if the current row number equals 3 (use break).


for i in range(1,5):
    for j in range(0,i):
        print("*", end=" ")
    print()



