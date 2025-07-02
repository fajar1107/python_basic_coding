# 7. Nested If-Elif-Else Logic
# Prompt the user to enter an integer:
# •	If the number is negative, print “Negative.”
# •	If it is 0, print “Zero.”
# •	If it is less than 10, print “Single digit positive.”
# •	Else, print “Multiple digit positive.”

number = int(input("Enter a number: "))

if(number<0):
    print("Negative.")
elif(number==0):
    print("Zero.")
elif(number>0 and number<10):
    print("Single digit positive.")
else:
    print("Multiple digit positive.")