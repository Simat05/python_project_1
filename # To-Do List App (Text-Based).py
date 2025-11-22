# To-Do List App (Text-Based)

tasks = []   
print("Welcome to the To-Do List Manager!")
print("Type 'exit' anytime to stop the app.\n")

while True:
    print("\nOptions:")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Mark task as complete")
    
    choice = input("\nChoose an option (1-4) or type 'exit': ").lower()

    if choice == "exit":
        break

    # ADD TASK
    elif choice == "1":
        task_input = input("Enter task (e.g., Buy milk - high): ")
        if "-" in task_input:
            task, priority = task_input.split("-", 1)
            tasks.append({"task": task.strip(), "priority": priority.strip(), "status": "pending"})
            print("✔ Task added!")
        else:
            print(" Please use the format: task - priority")

    # VIEW TASKS
    elif choice == "2":
        if not tasks:
            print(" No tasks yet.")
        else:
            print("\n Current To-Do List:")
            for index, t in enumerate(tasks, start=1):
                print(f"{index}. {t['task']} | Priority: {t['priority']} | Status: {t['status']}")

    # DELETE TASK
    elif choice == "3":
        if not tasks:
            print(" No tasks to delete.")
        else:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"🗑 Deleted: {removed['task']}")
            else:
                print(" Invalid task number.")

    # MARK COMPLETE
    elif choice == "4":
        if not tasks:
            print(" No tasks to mark.")
        else:
            num = int(input("Enter task number to mark as complete: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1]['status'] = "completed"
                print(f" Task '{tasks[num - 1]['task']}' marked as complete!")
            else:
                print(" Invalid task number.")

    else:
        print(" Invalid choice. Try again.")

# END SUMMARY
completed = sum(t['status'] == "completed" for t in tasks)
pending = sum(t['status'] == "pending" for t in tasks)

print("\n===============================")
print(" Summary")
print(f"✔ Completed Tasks: {completed}")
print(f" Pending Tasks: {pending}")
print(" Thanks for using the To-Do List App!")
print("===============================")
