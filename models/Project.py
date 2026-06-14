# class Project:
#     id_counter = 1

#     def __init__(self, title, description="", due_date=""):
#         self.id = Project.id_counter
#         Project.id_counter += 1

#         self.title = title
#         self.description = description
#         self.due_date = due_date

#         self.tasks = []

#     def add_task(self, task):
#         self.tasks.append(task)

#     def to_dict(self):
#         return {
#             "id": self.id,
#             "title": self.title,
#             "description": self.description,
#             "due_date": self.due_date,
#             "tasks": [t.to_dict() for t in self.tasks]
#         }

#     @staticmethod
#     def from_dict(data):
#         project = Project(data["title"], data["description"], data["due_date"])
#         project.id = data["id"]
#         return project

#     def __str__(self):
#         return f"Project {self.id}: {self.title}"






from  models.Task import Task


class Project:
    """
    Represents a project owned by a user.
    """

    id_counter = 1

    def __init__(self,title,description="",due_date=""):
        self.id = Project.id_counter
        Project.id_counter += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self,title,assigned_to=None ):
        task = Task(title=title,assigned_to=assigned_to)

        self.tasks.append(task)

        return task

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [
                task.to_dict()
                for task in self.tasks
            ]
        }

    def __str__(self):
        return self.title