from storage import load_data, save_data
from student import (add_student, update_student, delete_student, add_course,
                     calculate_average, get_grade, search_student_by_id, 
                     search_student_by_name)
from utils import validate_marks, validate_student_id, validate_name, format_student_display


def main():
    students = load_data()
    
    while True:
        print("\n" + "="*50)
        print("        STUDENT MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Add New Student")
        print("2. Update Student Name")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. View Student Details")
        print("6. Add Course to Student")
        print("7. Search Student")
        print("8. Exit")
        print("="*50)
        
        choice = input("\nEnter your choice (1-8): ")
        
        # Option 1: Add Student
        if choice == "1":
            print("\n--- Add New Student ---")
            
            student_id = input("Enter Student ID (e.g., S001): ").strip()
            if not validate_student_id(student_id):
                print("Error: Invalid ID format! Use format like S001, S002, etc.")
                continue
            
            if student_id in students:
                print("Error: Student ID already exists!")
                continue
            
            name = input("Enter Student Name: ").strip()
            if not validate_name(name):
                print("Error: Name cannot be empty!")
                continue
            
            if add_student(students, student_id, name):
                save_data(students)
        
        # Option 2: Update Student
        elif choice == "2":
            print("\n--- Update Student ---")
            student_id = input("Enter Student ID: ").strip()
            
            if student_id not in students:
                print("Error: Student not found!")
            else:
                print(f"Current name: {students[student_id]['name']}")
                new_name = input("Enter new name: ").strip()
                
                if not validate_name(new_name):
                    print("Error: Name cannot be empty!")
                elif update_student(students, student_id, new_name):
                    save_data(students)
        
        # Option 3: Delete Student
        elif choice == "3":
            print("\n--- Delete Student ---")
            student_id = input("Enter Student ID to delete: ").strip()
            
            if student_id not in students:
                print("Error: Student not found!")
            else:
                student_name = students[student_id]['name']
                confirm = input(f"Are you sure you want to delete {student_name} ({student_id})? (yes/no): ")
                
                if confirm.lower() == "yes":
                    if delete_student(students, student_id):
                        save_data(students)
        
        # Option 4: View All Students
        elif choice == "4":
            print("\n--- All Students ---")
            format_student_display(students)
        
        # Option 5: View Student Details
        elif choice == "5":
            print("\n--- View Student Details ---")
            student_id = input("Enter Student ID: ").strip()
            
            if student_id not in students:
                print("Error: Student not found!")
            else:
                info = students[student_id]
                print(f"\nStudent ID: {student_id}")
                print(f"Name: {info['name']}")
                print(f"\nCourses and Marks:")
                
                if not info["courses"]:
                    print("  No courses assigned yet.")
                else:
                    for course, marks in info["courses"].items():
                        print(f"  {course}: {marks}")
                    
                    avg = calculate_average(students, student_id)
                    grade = get_grade(avg)
                    print(f"\nAverage: {avg:.2f}")
                    print(f"Grade: {grade}")
        
        # Option 6: Add Course
        elif choice == "6":
            print("\n--- Add Course to Student ---")
            student_id = input("Enter Student ID: ").strip()
            
            if student_id not in students:
                print("Error: Student not found!")
            else:
                course_name = input("Enter Course Name: ").strip()
                
                if not course_name:
                    print("Error: Course name cannot be empty!")
                    continue
                
                try:
                    marks = int(input("Enter Marks (0-100): "))
                    
                    if not validate_marks(marks):
                        print("Error: Marks must be between 0 and 100!")
                    elif add_course(students, student_id, course_name, marks):
                        save_data(students)
                
                except ValueError:
                    print("Error: Please enter a valid number!")
        
        # Option 7: Search Student
        elif choice == "7":
            print("\n--- Search Student ---")
            print("1. Search by ID")
            print("2. Search by Name")
            search_choice = input("Choose (1 or 2): ")
            
            if search_choice == "1":
                student_id = input("Enter Student ID: ").strip()
                result = search_student_by_id(students, student_id)
                
                if result:
                    print(f"\nFound: {student_id} - {result['name']}")
                    if result['courses']:
                        print("Courses:")
                        for course, marks in result['courses'].items():
                            print(f"  {course}: {marks}")
                else:
                    print("Student not found!")
            
            elif search_choice == "2":
                name = input("Enter name to search: ").strip()
                results = search_student_by_name(students, name)
                
                if results:
                    print(f"\nFound {len(results)} student(s):")
                    for sid, info in results:
                        print(f"  {sid}: {info['name']}")
                else:
                    print("No students found!")
            
            else:
                print("Invalid choice!")
        
        # Option 8: Exit
        elif choice == "8":
            print("\nSaving data and exiting...")
            save_data(students)
            print("Goodbye!")
            break
        
        # Invalid choice
        else:
            print("\nInvalid choice! Please enter a number between 1 and 8.")


if __name__ == "__main__":
    main()