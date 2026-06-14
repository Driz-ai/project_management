from models.User import User


def test_user_creation():
    user = User("Alex", "alex@gmail.com")

    assert user.name == "Alex"
    assert user.email == "alex@gmail.com"
    assert isinstance(user.projects, list)


def test_add_project_from_user():
    user = User("Alex", "alex@gmail.com")

    project = user.add_project(title="CLI Tool",description="Test project")

    assert project.title == "CLI Tool"
    assert len(user.projects) == 1
    assert user.projects[0].title == "CLI Tool"


def test_user_to_dict():
    user = User("Alex", "alex@gmail.com")

    user.add_project("CLI Tool")

    data = user.to_dict()

    assert data["name"] == "Alex"
    assert "projects" in data
    assert isinstance(data["projects"], list)