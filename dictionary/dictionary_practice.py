inventory = {"apple": 50, "banana": 30, "orange": 20}
print("1:", inventory)

print("2:", inventory.get("mango", 0))

inventory.update({"mango": 15, "grape": 40, "apple": 60})
print("3:", inventory)

print("4:")
for product, stock in inventory.items():
    print(product, "->", stock)

sold_out = inventory.pop("orange")
print("5: removed orange, had", sold_out)
print(inventory)

inventory.setdefault("kiwi", 25)
inventory.setdefault("apple", 999)
print("6:", inventory)

print("7: total stock =", sum(inventory.values()))

backup = inventory.copy()
inventory.clear()
print("8:")
print("Backup:", backup)
print("Original:", inventory)
