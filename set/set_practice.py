yesterday = {"a.txt", "b.txt", "c.txt"}
today = {"b.txt", "c.txt", "d.txt"}

new_files = today - yesterday
deleted_files = yesterday - today
print("Task 2:")
print("New files:", new_files)
print("Deleted files:", deleted_files)

unchanged = yesterday & today
print("Task 3:")
print("Unchanged files:", unchanged)

changes = yesterday ^ today
print("Task 4:")
print("All changes:", changes)

all_files = yesterday | today
print("Task 5:")
print("All files:", all_files)
