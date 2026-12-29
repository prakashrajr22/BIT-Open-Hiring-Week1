tasks = []

print("DAILY TASK MANAGER")
print("------------------")

for i in range(5):
    task = input("Enter a task: ")
    tasks.append(task)

print("\nYOUR TASKS")
for i, task in enumerate(tasks, 1):
    print(i, "-", task)

completed = int(input("\nHow many tasks did you complete? "))

remaining = 5 - completed

print("\nTASK SUMMARY")
print("Completed:", completed)
print("Remaining:", remaining)

if remaining == 0:
    print("Excellent! All tasks completed.")
elif remaining <= 2:
    print("Good progress!")
else:
    print("Keep working on your tasks!")