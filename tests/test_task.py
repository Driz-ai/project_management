from models.Task import Task


def test_task_creation():
    task = Task("Build CLI", "Alex")

    assert task.title == "Build CLI"
    assert task.assigned_to == "Alex"
    assert task.status == "Pending"


def test_task_complete():
    task = Task("Build CLI")

    task.complete()

    assert task.status == "Completed"


def test_invalid_status():
    task = Task("Build CLI")

    try:
        task.status = "InvalidStatus"
        assert False  # should not reach here
    except ValueError:
        assert True