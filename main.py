from task import Task
from storage import save_tasks, load_tasks

tasks = load_tasks()
next_task_id = max((task.task_id for task in tasks), default=0) + 1


# 1. Add Task
def add_task():
    global next_task_id
    print("\n===== ADD NEW TASK =====")
    while True:
        title = input("Enter Task title: ").strip()
        if not title:
            print("Task title cannot be empty!\n")
        else:
            break

    description = input("Enter task description: ").strip()
    new_task = Task(next_task_id, title, description)
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"\nTask added successfully! Task ID: {next_task_id}")
    next_task_id += 1


# 2. View Task
def view_tasks():
    print("\n===== YOUR TASKS =====")
    if not tasks:
        print("No tasks found. Please add a task first!")
        return

    for task in tasks:
        task.display_task()
        print("-" * 30)


# 3. Update Task Title
def update_task_title():
    print("\n===== UPDATE TASK TITLE =====")
    if not tasks:
        print("No tasks available to update!")
        return
    
    while True:
        try:
            task_id = int(input("Enter Task ID: "))
            break
        
        except ValueError:
            print("Please enter a valid numeric Task ID!\n")
    for task in tasks:
        if task.task_id == task_id:
            print(f"Current Title: {task.title}")
            
            while True:
                new_title = input("Enter new title: ").strip()
                if not new_title:
                    print("Title cannot be empty!\n")
                else:
                    break
            task.title = new_title
            save_tasks(tasks)
            print("Task title updated successfully!")
            return

    print("Task ID not found!")


# 4. Update Task Description
def update_task_description():
    print("\n===== UPDATE TASK DESCRIPTION =====")
    if not tasks:
        print("No tasks available to update!")
        return
    
    while True:
        try:
            task_id = int(input("Enter Task ID: "))
            break
        except ValueError:
            print("Please enter a valid numeric Task ID!\n")

    for task in tasks:
        if task.task_id == task_id:
            print(f"Current Description: {task.description}")
            new_description = input("Enter new description: ").strip()
            task.description = new_description
            save_tasks(tasks)
            print("Task description updated successfully!")
            return

    print("Task ID not found!")


# 5. Delete Task
def delete_task():
    print("\n===== DELETE TASK =====")
    if not tasks:
        print("No tasks available to delete!")
        return

    while True:
        try:
            task_id = int(input("Enter Task ID to delete: "))
            break
        except ValueError:
            print("Please enter a valid numeric Task ID!\n")

    for task in tasks:
        if task.task_id == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print(f"\nTask {task_id} deleted successfully!")
            return

    print("Task ID not found!")


# 6. Mark Task Complete
def mark_task_complete():
    print("\n===== MARK TASK COMPLETE =====")
    if not tasks:
        print("No tasks available!")
        return
    while True:
        try:
            task_id = int(input("Enter Task ID: "))
            break
        except ValueError:
            print("Please enter a valid numeric Task ID!\n")
    for task in tasks:
        if task.task_id == task_id:
            if task.completed:
                print("This task is already completed!")
                return
            task.completed = True
            save_tasks(tasks)
            print(f"\nTask {task_id} marked as completed!")
            return

    print("Task ID not found!")


# 7. Show Menu
def show_menu():
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task Title")
    print("4. Update Task Description")
    print("5. Delete Task")
    print("6. Mark Task as Complete")
    print("7. Exit")


# 8. Main Function
def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-7): ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            update_task_title()

        elif choice == "4":
            update_task_description()

        elif choice == "5":
            delete_task()

        elif choice == "6":
            mark_task_complete()

        elif choice == "7":
            print("Exiting Task Manager. Bye! See you soon!")
            break

        else:
            print("Invalid choice! Please select between 1 and 7.")
            continue

        if choice in ["1", "2", "3", "4", "5", "6"]:
            while True:
                continue_choice = (
                    input(
                        "\nPress Enter button to return to menu or type 'exit' to quit: "
                    )
                    .strip()
                    .lower()
                )

                if continue_choice == "exit":
                    print("Exiting Task Manager. Bye! See you soon")
                    return
                elif continue_choice == "":
                    break

                else:
                    print("Invalid input! Please press Enter button or type 'exit'.")


# 9. Exception handaling
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nExiting Task Manager. Bye! See you soon")
