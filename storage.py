import json

def load_data():
    try:
        # Open and read the JSON file
        with open('students.json', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        # If file doesn't exist (first time running), return empty dict
        return {}
    except json.JSONDecodeError:
        # If file is corrupted/empty, return empty dict
        return {}
    
def save_data(students):
    with open('students.json', 'w') as file:
        json.dump(students, file, indent=4)