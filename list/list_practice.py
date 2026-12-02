shopping = ["milk", "bread", "butter", "milk", "cheese"]
print("Task 1:", shopping)

print("Task 2:")
print("Second item:", shopping[1])
print("Last item:", shopping[-1])
print("Total items:", len(shopping))

shopping.append("eggs")
shopping.insert(1, "bread")
print("Task 3:", shopping)

shopping.remove("milk")
print("Task 4:", shopping)

print("Task 5:")
print("milk still exists:", "milk" in shopping)
print("Items remaining:", len(shopping))

print("Task 6:")
for item in shopping:
    print(item)
print("Total items after loop:", len(shopping))

removed = shopping.pop()
print("Task 8:")
print("Removed item:", removed)
print("Updated list:", shopping)

unsorted_list = shopping.copy()
shopping.sort()
print("Task 9:")
print("Unsorted:", unsorted_list)
print("Sorted:", shopping)
