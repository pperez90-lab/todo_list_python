# To-Do List CLI Application

This project is a simple command-line To-Do List application written in Python. It was developed as part of my SE Foundations module to practice core Python concepts while building a practical, interactive tool that runs in the terminal.

## Features

- Add new tasks to an in-memory to-do list.
- View all current tasks in a numbered list.
- Delete tasks by selecting their list number.
- Clear feedback and error messages for invalid input or missing tasks.

## Technologies Used

- Python 3
- Standard library only (no external dependencies)

## How It Works

The application stores tasks in a Python list while the program is running. A simple menu loop prompts the user to choose between adding, viewing, deleting tasks, or quitting the application. Each action is handled by a dedicated function to keep the code organized and readable.

Input is captured using `input()`, and basic error handling with `try`/`except` ensures the program responds gracefully to invalid choices, non-numeric input when deleting tasks, and attempts to work with an empty task list.

## Getting Started

### Prerequisites

- Python 3 installed on your system (e.g., from https://www.python.org).

### Installation

1. Clone this repository:

https://github.com/pperez90-lab/todo_list_python.git

2. Navigate into the project directory:

## Usage

Run the application from the terminal:

- python todo_list.py

You will see a menu with the following options:

- `1` – Add a new task
- `2` – View all tasks
- `3` – Delete a task by its number
- `4` – Quit the application

Follow the on-screen prompts to manage your tasks. The program validates your input and provides clear messages if you enter an invalid option or try to delete a task that does not exist.

## Project Purpose

This project demonstrates my understanding of:

- Python syntax and data types
- Lists and control structures (`if` statements and loops)
- Functions and basic modular design
- User input handling and error handling in a CLI context

It serves as a foundation for building more advanced command-line tools in Python.
