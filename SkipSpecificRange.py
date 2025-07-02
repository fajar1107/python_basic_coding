# 5. Skip Specific Ranges
# Loop over numbers 1 to 50:
# •	Skip numbers between 20 and 30 (inclusive).
# •	Print all others.


for i in range(1,51):
    if(i>19 and i<31):
        continue
    print(i, end=" ")