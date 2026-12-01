conversions = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
    "meters_to_feet": 3.28084,
}

print("Options: km_to_miles, kg_to_pounds, meters_to_feet")
choice = input("Choose conversion: ")
if choice in conversions:
    value = float(input("Value: "))
    print("Result:", round(value * conversions[choice], 2))
else:
    print("Unknown conversion")