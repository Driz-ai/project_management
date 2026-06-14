from models.Project import Project


def test_project_creation():
    project = Project("CLI Tool", "My project", "2026-01-01")

    assert project.title == "CLI Tool"
    assert project.description == "My project"
    assert project.due_date == "2026-01-01"
    assert isinstance(project.tasks, list)


def test_add_task_to_project():
    project = Project("CLI Tool")

    task = project.add_task(
        title="Build CLI",
        assigned_to="Alex"
    )

    assert task.title == "Build CLI"
    assert task.assigned_to == "Alex"
    assert len(project.tasks) == 1
    assert project.tasks[0].title == "Build CLI"


def test_project_to_dict():
    project = Project("CLI Tool")

    project.add_task("Build CLI")

    data = project.to_dict()

    assert data["title"] == "CLI Tool"
    assert "tasks" in data
    assert isinstance(data["tasks"], list)