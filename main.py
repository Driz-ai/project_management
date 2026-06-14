import argparse
import json
import os

from models.User import User
from models.Project import Project
from models.Task import Task

DATABASE = "data/database.json"






def load_data():
    if not os.path.exists(DATABASE):
        return {"users": []}

    try:
        with open(DATABASE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"users": []}


def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)







def get_users(data):
    users = []
    for u in data["users"]:
        user = User(u["name"], u["email"])
        user.id = u["id"]

        for p in u.get("projects", []):
            project = Project(p["title"], p["description"], p["due_date"])
            project.id = p["id"]

            for t in p.get("tasks", []):
                task = Task(t["title"])
                task.id = t["id"]
                task.status = t["status"]
                task.assigned_to = t["assigned_to"]
                project.tasks.append(task)

            user.projects.append(project)

        users.append(user)

    return users


def save_users(users):
    data = {
        "users": [u.to_dict() for u in users]
    }
    save_data(data)








def find_user(users, name):
    return next((u for u in users if u.name == name), None)


def find_project(user, title):
    return next((p for p in user.projects if p.title == title), None)


def find_task(project, title):
    return next((t for t in project.tasks if t.title == title), None)







def add_user(args):
    data = load_data()
    users = get_users(data)

    if find_user(users, args.name):
        print("User already exists")
        return

    user = User(args.name, args.email)
    users.append(user)

    save_users(users)
    print(f"User '{args.name}' created")


def add_project(args):
    data = load_data()
    users = get_users(data)

    user = find_user(users, args.user)
    if not user:
        print("User not found")
        return

    project = user.add_project(args.title, args.description, args.due_date)

    save_users(users)
    print(f"Project '{project.title}' added to {user.name}")


def add_task(args):
    data = load_data()
    users = get_users(data)

    user = find_user(users, args.user)
    if not user:
        print("User not found")
        return

    project = find_project(user, args.project)
    if not project:
        print("Project not found")
        return

    task = project.add_task(args.title, args.assigned_to)

    save_users(users)
    print(f"Task '{task.title}' added to project '{project.title}'")


def complete_task(args):
    data = load_data()
    users = get_users(data)

    user = find_user(users, args.user)
    if not user:
        print("User not found")
        return

    project = find_project(user, args.project)
    if not project:
        print("Project not found")
        return

    task = find_task(project, args.task)
    if not task:
        print("Task not found")
        return

    task.complete()

    save_users(users)
    print(f"Task '{task.title}' completed")







def main():
    parser = argparse.ArgumentParser(description="Project Management CLI")

    subparsers = parser.add_subparsers(dest="command")

    



    user_parser = subparsers.add_parser("add-user")
    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", required=True)
    user_parser.set_defaults(func=add_user)

    





    project_parser = subparsers.add_parser("add-project")
    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", default="")
    project_parser.add_argument("--due_date", default="")
    project_parser.set_defaults(func=add_project)

    




    task_parser = subparsers.add_parser("add-task")
    task_parser.add_argument("--user", required=True)
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.add_argument("--assigned_to", default=None)
    task_parser.set_defaults(func=add_task)

    




    complete_parser = subparsers.add_parser("complete-task")
    complete_parser.add_argument("--user", required=True)
    complete_parser.add_argument("--project", required=True)
    complete_parser.add_argument("--task", required=True)
    complete_parser.set_defaults(func=complete_task)




    args = parser.parse_args()




    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()







if __name__ == "__main__":
    main()