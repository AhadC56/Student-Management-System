def validate_marks(marks):
    """Check if marks are between 0 and 100"""
    return 0 <= marks <= 100


def validate_student_id(student_id):
    """Check if student ID format is valid (starts with S followed by numbers)"""
    if len(student_id) < 2:
        return False
    return student_id[0].upper() == 'S' and student_id[1:].isdigit()


def validate_name(name):
    """Check if name is not empty"""
    return name and name.strip()


def format_student_display(students):
    """Display all students in a formatted table"""
    from student import calculate_average, get_grade
    
    if not students:
        print("No students in the system!")
        return
    
    print(f"\n{'ID':<10} {'Name':<20} {'Courses':<10} {'Average':<10} {'Grade'}")
    print("-" * 65)
    
    for sid, info in students.items():
        num_courses = len(info["courses"])
        avg = calculate_average(students, sid)
        grade = get_grade(avg) if avg > 0 else "N/A"
        print(f"{sid:<10} {info['name']:<20} {num_courses:<10} {avg:<10.2f} {grade}")