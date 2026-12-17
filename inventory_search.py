items = [
    {"name": "Pen", "price": 10, "qty": 50},
    {"name": "Notebook", "price": 45, "qty": 20},
    {"name": "Bag", "price": 350, "qty": 5},
    {"name": "Marker", "price": 25, "qty": 0},
]

search = input("Search for an item (leave blank for all): ").strip().lower()
matches = [item for item in items if search in item["name"].lower()]

if not matches:
    print("No items found")
else:
    for item in sorted(matches, key=lambda x: x["price"]):
        status = "In stock" if item["qty"] > 0 else "Out of stock"
        print(f"{item['name']:<10} Rs. {item['price']:>4}  {status}")