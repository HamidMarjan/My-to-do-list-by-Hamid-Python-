
def show_menu ():
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task complete")
    print("4. Exit")

def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

tasks = load_tasks()    

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter task:  ")
        tasks.append("[ ] " + task)
        save_tasks(tasks)
        print("Task added!")

    elif choice == "2":
         print("\nYour Tasks:")
         for i, task in enumerate(tasks, start=1):
             print(f"{i}. {task}")
                   

    elif choice == "3":
        num = int(input("Enter task number to toggle: "))
        if "[ ]" in tasks[num - 1]:
            tasks[num - 1] = tasks[num - 1].replace("[ ]", "[x]", 1)
        else:
            tasks[num - 1] = tasks[num - 1].replace("[x]", "[ ]", 1)
        save_tasks(tasks)
        print("Tasks updated!")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
