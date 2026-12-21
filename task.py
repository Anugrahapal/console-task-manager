class Task:

    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description or "Not provided"
        self.completed = False

    def display_task(self):
        status = "Completed" if self.completed else "Pending"

        print(f"Task ID: {self.task_id}")
        print(f"Title: {self.title}")
        print(f"Description: {self.description}")
        print(f"Status: {status}")
