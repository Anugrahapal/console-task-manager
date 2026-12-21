# Task Manager with File-Based Storage

A simple command-line Task Manager built using Python. It allows users to add, view, update, delete, and manage their tasks through an interactive menu.

The application uses JSON file storage to save task information automatically. This means tasks remain saved even after closing the application and can be accessed again whenever it is started.

This project was developed as part of my **Software Development Internship at Cognifyz Technologies** to gain practical experience with Python programming, Object-Oriented Programming, and file handling.

## Features

- **Add Task:** Create a new task by entering its title and description.
- **View Tasks:** Display all available tasks with their IDs and completion status.
- **Update Task Title:** Change the title of an existing task.
- **Update Task Description:** Edit the description of a task.
- **Delete Task:** Remove a task using its unique ID.
- **Mark as Complete:** Change a task's status from Pending to Completed.
- **File-Based Storage:** Save task information in a JSON file so it is not lost when the application closes.
- **Automatic Data Loading:** Load previously saved tasks whenever the application starts.
- **Automatic Saving:** Save changes whenever a task is added, updated, deleted, or marked as complete.
- **Input Validation:** Handle empty titles, invalid task IDs, and incorrect inputs.
- **Error Handling:** Handle missing, empty, or invalid JSON files.

## Technologies Used

- Python
- JSON
- Object-Oriented Programming (OOP)
- Functions and Classes
- Lists and Dictionaries
- File Handling
- Exception Handling

## Project Structure

```text
Task_Manager/
│
├── main.py
├── task.py
├── storage.py
├── tasks.json
└── README.md
```

### File Description

| File         | Description                                                                   |
| ------------ | ----------------------------------------------------------------------------- |
| `main.py`    | Contains the main program, interactive menu, and task management functions.   |
| `task.py`    | Contains the Task class used to create and manage individual tasks.           |
| `storage.py` | Handles saving tasks to and loading tasks from the JSON file.                 |
| `tasks.json` | Stores task details such as IDs, titles, descriptions, and completion status. |
| `README.md`  | Provides information about the project and instructions for running it.       |

## Getting Started

Follow these steps to run the project on your computer.

### 1. Download the Project

Download the project files and extract them into a folder on your computer.

### 2. Open the Project Folder

Open the project folder in VS Code or your preferred code editor.

### 3. Run the Application

Open the terminal inside the project folder and execute:

```bash
python main.py
```

The Task Manager will start running in your terminal.

## How to Use

After starting the application, you will see the following menu:

```text
===== TASK MANAGER =====

1. Add Task
2. View Tasks
3. Update Task Title
4. Update Task Description
5. Delete Task
6. Mark Task as Complete
7. Exit

Enter your choice:
```

Enter the number corresponding to the operation you want to perform and follow the instructions displayed on the screen.

After completing an operation:

- Press **Enter** to return to the main menu.
- Type **exit** to close the application.

## Data Storage

The application uses Python's built-in `json` module to store task information in the `tasks.json` file.

Here's how the storage works:

- Previously saved tasks are loaded automatically when the application starts.
- New tasks are saved automatically after being created.
- Any updates or changes to existing tasks are saved automatically.
- Deleted tasks are removed from the saved data.
- Task IDs continue from the next available ID.
- All saved tasks remain available even after closing and reopening the application.

This allows users to manage their tasks without losing their data every time the program is closed.

## Input Validation and Error Handling

Basic input validation and error handling have been added to make the application more reliable and easier to use.

Some examples include:

- Task titles cannot be empty.
- Task IDs must be entered as valid numbers.
- The application checks whether a task exists before updating or deleting it.
- A completed task cannot be marked as completed again.
- Invalid menu choices and unexpected inputs are handled with appropriate messages.
- Missing or empty JSON files are handled during application startup.
- Invalid JSON data is detected and reported.

## What I Learned

While working on this project, I gained practical experience with:

- Creating and working with Python classes and objects.
- Organizing code into separate files and reusable functions.
- Managing data using lists and dictionaries.
- Reading and writing data using file handling.
- Storing and retrieving information in JSON format.
- Implementing persistent data storage.
- Handling invalid inputs and file-related exceptions.
- Understanding how different Python modules work together.

## Future Improvements

Some features I would like to explore in future versions:

- Add priorities to tasks.
- Set due dates and deadlines.
- Add options to search and filter tasks.
- Explore database integration for better data management.

## Internship Details

| Detail       | Information                          |
| ------------ | ------------------------------------ |
| Organization | Cognifyz Technologies                |
| Internship   | Software Development                 |
| Task         | Task 5                               |
| Project      | Task Manager with File-Based Storage |

---

**Thank you for visiting my project!**

Feel free to explore the code and share your feedback.
