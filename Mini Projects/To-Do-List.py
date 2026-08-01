tasks = []

while True:
    print("\n---- To-Do List ----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == '1':
        task = input("Enter task: ")
        tasks.append({"task": task, "done": False})
        print("Task added!")

    elif choice == '2':
        if not tasks:
            print("No tasks found.")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks, start=1):
                status = "Done" if t["done"] else "Pending"
                print(f"{i}. [{status}] {t['task']}")

    elif choice == '3':
        if not tasks:
            print("No tasks available to mark.")
        else:
            try:
                num = int(input("Enter task number: "))

                if 1 <= num <= len(tasks):
                    tasks[num - 1]["done"] = True
                    print("Task marked as completed!")
                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

    elif choice == '4':
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose between 1 and 4.")