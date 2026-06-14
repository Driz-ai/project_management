# from person import Person


# class User(Person):
#     id_counter = 1

#     def __init__(self, name, email):
#         super().__init__(name, email)

#         self.id = User.id_counter
#         User.id_counter += 1

#         self.projects = []

#     @property
#     def name(self):
#         return self._name

#     @name.setter
#     def name(self, value):
#         if not value:
#             raise ValueError("Name cannot be empty")
#         self._name = value

#     def add_project(self, project):
#         self.projects.append(project)

#     def __str__(self):
#         return f"User {self.id}: {self.name}"





from models.Project import Project


class Person:
    """
    Base class.
    """

    def __init__(self,name,email):
        self.name = name
        self.email = email


class User(Person):
    """
    User owns projects.
    """

    id_counter = 1

    def __init__(self,name,email):
        super().__init__(name, email)

        self.id = User.id_counter
        User.id_counter += 1

        self.projects = []

    def add_project(self,title,description="",due_date=""):
        project = Project(title,description,due_date)
        self.projects.append(project)

        return project

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict()
                for p in self.projects]
        }

    def __str__(self):
        return f"{self.name} ({self.email})"