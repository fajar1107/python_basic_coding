# 9. Nested For Loop with Continue

# Loop over numbers 1–10. For each number, print all numbers 1–5. If the outer loop number equals 5, skip printing inner numbers (use continue).


for i in range(1, 11):
    if(i==5):
        continue
    for j in range(1, 6):
        print(j, end=" ")
    print("\n")