
even = 0
odd = 0

for num in input("Enter numbers: ").split(" "):
    if int(num) % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers:", even)
print("Odd numbers:", odd)