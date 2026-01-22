# Tiny To-Do Tracker
tasks = []

# Step 1: Enter tasks
while True:
    task = input("Enter a task: ")
    tasks.append(task)
    more = input("Add another task? (yes/no): ").lower()
    if more != 'yes':
        break

print("\nYour tasks for today are:")
for i, task in enumerate(tasks, 1):
    print(f"{i}. {task}")

# Step 2: Mark tasks as done
done_tasks = []

for task in tasks:
    confirm = input(f"Have you done '{task}'? (yes/no): ").lower()
    if confirm == 'yes':
        done_tasks.append(task)

# Step 3: Show summary
not_done = [task for task in tasks if task not in done_tasks]

print("\n--- TASK SUMMARY ---")
print(f"Total tasks       : {len(tasks)}")
print(f"Completed tasks   : {len(done_tasks)} -> {done_tasks}")
print(f"Remaining tasks   : {len(not_done)} -> {not_done}")

if len(done_tasks) == len(tasks):
    print("🎉 Congratulations! You completed all your tasks!")
