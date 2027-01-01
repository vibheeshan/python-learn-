balance = float(input("Starting amount: "))
rate = float(input("Yearly interest rate (%): "))
years = int(input("Number of years: "))

for year in range(1, years + 1):
    balance += balance * rate / 100
    print(f"Year {year}: {round(balance, 2)}")

print("Final amount:", round(balance, 2))