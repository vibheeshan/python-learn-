
items = input("Enter items separated by commas: ").split(",")
items = [item.strip() for item in items]

print("Original:", items)
print("Reversed:", items[::-1])