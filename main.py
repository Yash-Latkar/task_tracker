import datetime
import json

file_path = "./tasks.json"

def load_tasks():
    tasks = []
    try:
        with open(file=file_path, mode="r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Not valid JSON")
    except Exception as e:
        print(f"An error {e} occured ")
    return tasks


def save_tasks(tasks):
    try:
        with open(file=file_path, mode="w") as file:
            json.dump(tasks, file, indent=4)
    except Exception as e:
        print(f"An error {e} occured ")

def add_task():
    tasks = load_tasks()
    list_of_IDs = []
    current_ID = 0
    for task in tasks:
        list_of_IDs.append(task["id"])
    if len(list_of_IDs) == 0:
        current_ID = 1
    else:
        current_ID = max(list_of_IDs) + 1

    current_datetime = str(datetime.datetime.now())
    description = input("Enter description of task: ")
    while True:
        status = input("Enter status of task(todo, in-progress, done): ")
        if status.lower() == "todo" or status.lower() == "in-progress" or status.lower() == "done":
            break
    createdAt = current_datetime
    updatedAt = current_datetime

    new_task = {
        "id": current_ID,
        "description": description,
        "status": status.lower(),
        "createdAt": createdAt,
        "updatedAt": updatedAt
    }

    tasks.append(new_task)
    save_tasks(tasks)

def list_tasks():
    tasks = load_tasks()
    display_choice = int(input("1-List all tasks\n2-List all tasks that are done\n3-List all tasks that are not done\n4-List all tasks that are in progress\nEnter choice: "))

    display_task = tasks

    if display_choice == 1:
        display_task = tasks

    elif display_choice == 2:
        display_task = [task for task in tasks if task["status"] == "done"]

    elif display_choice == 3:
        display_task = [task for task in tasks if task["status"] != "done"]

    elif display_choice == 4:
        display_task = [task for task in tasks if task["status"] == "in-progress"]

    else:
        print("Invalid input")
        return

    if len(display_task) == 0:
        print("No tasks found")
        return

    for task in display_task:
        for key, value in task.items():
            print(f"{key}: {value}")
        print()

def update_task():
    tasks = load_tasks()
    modify_ID = int(input("Enter taskId to modify: "))
    current_datetime = str(datetime.datetime.now())
    task_found = False

    for task in tasks:
        if task["id"] == modify_ID:
            modified_desc = input("Enter modified description: ")
            task_found = True
            task["description"] = modified_desc
            task["updatedAt"] = current_datetime

    if not task_found:
        print("Task doesn't exist")
        return

    save_tasks(tasks)

def delete_task():
    tasks = load_tasks()
    delete_ID = int(input("Enter taskId to delete: "))
    task_to_delete = None

    for task in tasks:
        if task["id"] == delete_ID:
            task_to_delete = task

    if task_to_delete == None:
        print("Task doesn't exist")
        return

    tasks.remove(task_to_delete)

    save_tasks(tasks)

def mark_task():
    tasks = load_tasks()
    mark_ID = int(input("Enter taskId to mark: "))
    current_datetime = str(datetime.datetime.now())
    task_found = False

    for task in tasks:
        if task["id"] == mark_ID:
            task_found = True
            while True:
                modified_status = input("Enter in-progress or done: ")
                if modified_status.lower() == "done" or modified_status.lower() == "in-progress":
                    task["status"] = modified_status.lower()
                    task["updatedAt"] = current_datetime
                    save_tasks(tasks)
                    break
                else:
                    print("Invalid input")

    if not task_found:
        print("Task doesn't exist")
        return

def main():
    while True:
        print("TO-DO List")
        try:
            choice = int(input("1-Add Task\n2-List Tasks\n3-Update Task\n4-Delete Task\n5-Mark Task\n6-Exit\nEnter choice: "))
            if choice == 6:
                break
            elif choice == 1:
                add_task()
            elif choice == 2:
                list_tasks()
            elif choice == 3:
                update_task()
            elif choice == 4:
                delete_task()
            elif choice == 5:
                mark_task()
            else:
                print("Invalid input")
        except ValueError:
            print("Invalid data type")

if __name__ == "__main__":
    main()
