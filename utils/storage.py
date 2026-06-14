import json
import os

DATABASE = "data/database.json"


def load_data():
    """
    Load JSON data.
    """

    try:
        if not os.path.exists(DATABASE):
            return []

        with open(DATABASE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print("Invalid JSON file")
        return []


def save_data(data):
    """
    Save JSON data.
    """

    with open(DATABASE, "w") as file:
        json.dump(data,file,indent=4 )
        