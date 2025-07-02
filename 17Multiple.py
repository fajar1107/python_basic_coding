# 13. Find the First Multiple of 17 Greater Than 100
# Use a while loop to find and print the first multiple of 17 greater than 100.

i = 100
while True:
    if(i%17==0):
        print(i, "is the fist multiple of 17 greater than 100.")
        break
    i += 1