# Project Manager CLI

A simple command-line application for managing Users, Projects, and Tasks.

## Features

* Add users
* Add projects
* Add tasks
* Complete tasks
* Save data using JSON
* Unit testing with unittest
* Uses OOP concepts (Classes, Inheritance, Composition)

## Project Structure

```text
cli_project/
│
├── main.py
├── requirements.txt
├── README.md
│
├── data/
│   └── database.json
│
├── models/
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── utils/
│   └── storage.py
│
└── tests/
    └── test_app.py
```

## Installation

```bash
pip install -r requirements.txt
```

## Example Commands

Add User:

```bash
python main.py add-user --name "Alex" --email "alex@test.com"
```

Add Project:

```bash
python main.py add-project --user "Alex" --title "CLI Tool"
```

Add Task:

```bash
python main.py add-task --project "CLI Tool" --title "Implement add-task"
```

## Run Tests

```bash
python -m unittest tests/test_app.py
```

## Known Issues

* IDs reset when the application restarts.
* Data is stored in a JSON file only.
* Delete functionality is not implemented.
