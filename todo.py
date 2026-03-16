import os

TODO_FILE = "tasks.txt"

def load_tasks():
    tasks = []
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as file:
            for line in file:
                tasks.append(line.strip())
    return tasks

def save_tasks(tasks):
    with open(TODO_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("\n📋 No tasks yet!\n")
    else:
        print("\n📋 Your To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"  {i}. {task}")
        print()

def main():
    tasks = load_tasks()
    print("✅ Welcome to Your To-Do List!")

    while True:
        print("What would you like to do?")
        print("  1 - View tasks")
        print("  2 - Add a task")
        print("  3 - Complete a task")
        print("  4 - Delete a task")
        print("  5 - Quit")

        choice = input("\nEnter choice (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            task = input("Enter new task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
                print(f"✅ Added: '{task}'\n")

        elif choice == "3":
            show_tasks(tasks)
            try:
                num = int(input("Enter task number to mark complete: "))
                if 1 <= num <= len(tasks):
                    done = tasks.pop(num - 1)
                    save_tasks(tasks)
                    print(f"🎉 Completed and removed: '{done}'\n")
                else:
                    print("❌ Invalid number.\n")
            except ValueError:
                print("❌ Please enter a number.\n")

        elif choice == "4":
            show_tasks(tasks)
            try:
                num = int(input("Enter task number to delete: "))
                if 1 <= num <= len(tasks):
                    deleted = tasks.pop(num - 1)
                    save_tasks(tasks)
                    print(f"🗑️ Deleted: '{deleted}'\n")
                else:
                    print("❌ Invalid number.\n")
            except ValueError:
                print("❌ Please enter a number.\n")

        elif choice == "5":
            print("👋 See you later!")
            break

        else:
            print("❌ Please enter 1–5.\n")

main()
