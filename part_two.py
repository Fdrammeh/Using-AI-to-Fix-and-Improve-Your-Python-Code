print("=" * 35)
print("To do tasks")
print("=" * 35)

# Use lists [] instead of tuples () so they can be modified
tasks = ["homework", "laundry", "cooking"]

# Add an item
tasks.append("walking")
print("Updated tasks:", tasks)

# Ask for user input
print("What would you like to do?")
new_task = input("Enter a new task: ")
tasks.append(new_task)

# Remove the last item (no math needed for the index, use -1)
if tasks:
    removed = tasks.pop(-1)
    print(f"Removed '{removed}'")

print("Final Tasks:")
print(tasks)