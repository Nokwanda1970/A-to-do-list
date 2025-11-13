
while True:
    print("\n==== TO-DO LIST MENU ====")
    print("1. View Tasks")
    print("2. Add New Task")
    print("3. Remove Task")
    print("4. Exit")
    
    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        if not task:
            print("\nNo tasks in your to-do list.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(task, start=1):
                print(f"{i}. {task}")

    elif choice == '2':
        new_task = input("\nEnter the new task: ")
        print(f" '{new_task}' has been added to your list.")

    elif choice == '3':
        if not task:
            print("\nYour to-do list is empty. Nothing to remove.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(task, start=1):
                print(f"{i}. {task}")
            try:
                task_num = int(input("Enter the task number to remove: "))
                if 1 <= task_num <= len(task):
                    removed = task.pop(task_num - 1)
                    print(f"'{removed}' has been removed.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == '4':
        print("\nExiting the program.ube nelilanga lelihle!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 4.")