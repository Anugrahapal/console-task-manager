import json
from task import Task


# 1. Save Task
def save_tasks(tasks):
    task_data = []
    for task in tasks:
        task_dict = {
            "task_id": task.task_id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed,
        }
        task_data.append(task_dict)
    with open("tasks.json", "w") as file:
        json.dump(task_data, file, indent=4)


# 2. Load Task
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            content = file.read().strip()

            if not content:
                return []

            task_data = json.loads(content)

        tasks = []

        for item in task_data:
            task = Task(item["task_id"], item["title"], item["description"])
            task.completed = item["completed"]
            tasks.append(task)

        return tasks

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        raise ValueError("tasks.json contains invalid data. Please check the file.")
