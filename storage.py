import json

def load_data():
    """Load student data from JSON file"""
    try:
        with open('students.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}


def save_data(students):
    """Save student data to JSON file"""
    with open('students.json', 'w') as file:
        json.dump(students, file, indent=4)