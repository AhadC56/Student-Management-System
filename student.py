def add_student(students, student_id, name):
    #If student already exists
    if student_id in students:
        return False
    
    #Add student
    students[student_id] = {
        "name": name,
        "courses": {}
    }
    return True

def add_course(students, student_id, course_name, grade):
    if student_id not in students:
        print("Error: Student not found")
        return False
    
    if grade < 0 or grade > 100:
        print("Error: Grades must be between 0 and 100")
        return False
    
    students[student_id]["courses"][course_name] = grade
    print(f"Course {course_name} added with marks {grade}")
    return True
    
def calculate_average(students, student_id):
    if student_id not in students:
        return None
    
    courses = students[student_id]["courses"]

    if len(courses) == 0:
        return 0
    
    total = sum(courses.values())
    average = total / len(courses)

    return average

def get_grade(average):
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
    
def delete_student(students, student_id):
    if student_id not in students:
        print("Error: Student not found")
        return False
    
    del students[student_id]
    print(f"Student {student_id} deleted!")
    return True
        


