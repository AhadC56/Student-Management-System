def add_student(students, student_id, name):
    """Add a new student"""
    if student_id in students:
        print("Error: Student ID already exists!")
        return False
    
    students[student_id] = {
        "name": name,
        "courses": {}
    }
    print(f"Student {name} added successfully!")
    return True


def update_student(students, student_id, new_name):
    """Update student name"""
    if student_id not in students:
        print("Error: Student not found!")
        return False
    
    students[student_id]["name"] = new_name
    print(f"Student {student_id} updated successfully!")
    return True


def delete_student(students, student_id):
    """Delete a student"""
    if student_id not in students:
        print("Error: Student not found!")
        return False
    
    del students[student_id]
    print(f"Student {student_id} deleted!")
    return True


def add_course(students, student_id, course_name, marks):
    """Add a course and marks to a student"""
    if student_id not in students:
        print("Error: Student not found!")
        return False
    
    if marks < 0 or marks > 100:
        print("Error: Marks must be between 0 and 100!")
        return False
    
    students[student_id]["courses"][course_name] = marks
    print(f"Course {course_name} added with marks {marks}")
    return True


def calculate_average(students, student_id):
    """Calculate average marks for a student"""
    if student_id not in students:
        return None
    
    courses = students[student_id]["courses"]
    
    if len(courses) == 0:
        return 0
    
    total = sum(courses.values())
    average = total / len(courses)
    
    return average


def get_grade(average):
    """Convert average to letter grade"""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def search_student_by_id(students, student_id):
    """Search student by ID"""
    if student_id in students:
        return students[student_id]
    return None


def search_student_by_name(students, name):
    """Search students by name (partial match)"""
    results = []
    for sid, info in students.items():
        if name.lower() in info['name'].lower():
            results.append((sid, info))
    return results