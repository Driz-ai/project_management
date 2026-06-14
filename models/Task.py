# class Task:
#     id_counter = 1 

#     def __init__(self,title,assigned_to="", status="pending"):
#         self.id = Task.id_counter
#         self.status = status
#         Task.id_counter += 1

#         self.title = title
#         self.assgned_to = assigned_to
#     def complete(self):
#         self.status = "completed"  

#     def __str__(self):
#         return f"Task {self.id}: {self.title} [{self.status}]"


class Task:
    """
    Represents a task inside a project.
    """

    id_counter = 1

    def __init__(self, title, assigned_to=None):
        self.id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.status = "Pending"
        self.assigned_to = assigned_to

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        allowed = ["Pending", "Completed"]

        if value not in allowed:
            raise ValueError(
                "Status must be Pending or Completed"
            )

        self._status = value

    def complete(self):
        self.status = "Completed"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }

    def __str__(self):
        return f"[{self.status}] {self.title}"