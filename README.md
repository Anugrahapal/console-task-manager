# Console-Based Task Manager

A simple command-line Task Manager built using Python. It helps users organize their tasks by allowing them to add, view, update, delete, and track task completion.

This project was developed as part of my **Software Development Internship at Cognifyz Technologies** to improve my Python programming skills and gain practical experience with Object-Oriented Programming.

## Features

- **Add Task:** Create a new task with a title and description.
- **View Tasks:** Display all available tasks with their IDs and completion status.
- **Update Task Title:** Change the title of an existing task.
- **Update Task Description:** Edit the description of a task.
- **Delete Task:** Remove a task using its unique ID.
- **Mark as Complete:** Update a pending task's status to completed.
- **Input Validation:** Handle empty titles, invalid task IDs, and incorrect inputs.
- **Interactive Menu:** Navigate through different operations and exit the application easily.

## Technologies Used

- Python 5
- Object-Oriented Programming (OOP)
- Functions and Classes
- Lists and Loops
- Conditional Statements
- Exception Handling

## Project Structure

```text
Task_Manager/
│
├── main.py
├── task.py
└── README.md
```

### File Description

| File        | Description                                                             |
| ----------- | ----------------------------------------------------------------------- |
| `main.py`   | Contains the main program, menu, and task management functions.         |
| `task.py`   | Contains the Task class used to create and manage individual tasks.     |
| `README.md` | Provides information about the project and instructions for running it. |

## Getting Started

Follow these steps to run the project on your local machine.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd Task_Manager
```

### 3. Run the Application

```bash
python main.py
```

The Task Manager will start running in your terminal.

## How to Use

Once you run the application, you will see the following menu:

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

After completing an operation, you can:

- Press **Enter** to return to the main menu.
- Type **exit** to close the application.

## Input Validation

Basic input validation has been added to make the application more reliable and easier to use.

Some examples include:

- Task titles cannot be empty.
- Task IDs must be entered as valid numbers.
- The application checks whether a task exists before updating or deleting it.
- A completed task cannot be marked as completed again.
- Invalid menu choices and unexpected inputs are handled with appropriate messages.

## Current Limitations

- Tasks are stored in a Python list while the application is running.
- All tasks are lost when the application is closed.
- There is currently no file-based or database storage.

These limitations can be addressed in future versions of the project.

## What I Learned

While working on this project, I got practical experience with:

- Creating and working with Python classes and objects.
- Organizing code into smaller, reusable functions.
- Managing data using Python lists.
- Building an interactive, menu-driven application.
- Using loops and conditional statements to control program flow.
- Handling invalid inputs and exceptions.
- Understanding how different parts of a Python application work together.

## Future Improvements

Some features I would like to explore in future versions:

- Save tasks in a file so they remain available after closing the application.
- Add task priorities.
- Add due dates and deadlines.
- Implement task searching and filtering.

## Internship Details

| Detail       | Information                |
| ------------ | -------------------------- |
| Organization | Cognifyz Technologies      |
| Internship   | Software Development       |
| Project      | Console-Based Task Manager |

---

**Thank you for visiting my project!**

If you find this project useful, feel free to explore the code and share your feedback.
