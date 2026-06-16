
tasks = []

while True:

    print("\n" + "=" * 45)
    print("         TO-DO LIST APPLICATION")
    print("=" * 45)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    print("=" * 45)

    choice = input("Enter Your Choice (1-5): ")
    if choice == "1":
        task = input("Enter New Task: ")
        tasks.append(task)
        print("Task Added Successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No Tasks Available!")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == "3":
        if len(tasks) == 0:
            print("No Tasks Available to Update!")
        else:
            print("\nCurrent Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

            task_no = int(input("Enter Task Number to Update: "))

            if 1 <= task_no <= len(tasks):
                new_task = input("Enter Updated Task: ")
                tasks[task_no - 1] = new_task
                print("Task Updated Successfully!")
            else:
                print("Invalid Task Number!")

    elif choice == "4":
        if len(tasks) == 0:
            print("No Tasks Available to Delete!")
        else:
            print("\nCurrent Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

            task_no = int(input("Enter Task Number to Delete: "))

            if 1 <= task_no <= len(tasks):
                removed_task = tasks.pop(task_no - 1)
                print(f"Task '{removed_task}' Deleted Successfully!")
            else:
                print("Invalid Task Number!")

    elif choice == "5":
        print("Thank You for Using the To-Do List Application!")
        break

    else:
        print("Invalid Choice! Please Try Again.")