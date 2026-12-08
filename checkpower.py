
num = int(input("Enter the number: "))
power = int(input("Enter the power: "))

result = num ** power

print("Answer:", result)

n = result

if num > 1:
    while n % num == 0:
        n = n // num

    if n == 1:
        print(f"Power of {num}: True")
    else:
        print(f"Power of {num}: False")
else:
    print("Enter a number greater than 1")
