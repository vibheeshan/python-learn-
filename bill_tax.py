
price = float(input("Item price: "))
tax_percent = float(input("Tax percentage: "))

tax = price * tax_percent / 100
print("Tax:", round(tax, 2))
print("Total to pay:", round(price + tax, 2))