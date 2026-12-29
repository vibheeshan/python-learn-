# number_square_check.py
number = int(input("Enter a number: "))

root = int(number ** 0.5)
if root * root == number:
    print(number, "is a perfect square")
else:
    print(number, "is not a perfect square")