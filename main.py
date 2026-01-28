from storage import load_data, save_data
from student import add_student, add_course, calculate_average, get_grade, delete_student

def main():
    students = load_data()
    
    while True:
        print("\n" + "="*40)
        print("   STUDENT MANAGEMENT SYSTEM")
        print("="*40)
        print("1. Add New Student")
        print("2. View All Students")
        print("3. View Student Details")
        print("4. Add Course to Student")
        print("5. Delete Student")
        print("6. Exit")
        print("="*40)
        
        choice = input("\nEnter your choice (1-6): ")
        
        # Option 1: Add Student
        if choice == "1":
            print("\n--- Add New Student ---")
            student_id = input("Enter Student ID (e.g., S001): ")
            name = input("Enter Student Name: ")
            
            if add_student(students, student_id, name):
                save_data(students)
        
        # Option 2: View All Students
        elif choice == "2":
            print("\n--- All Students ---")
            if not students:
                print("No students in the system!")
            else:
                print(f"\n{'ID':<10} {'Name':<20} {'Courses':<10} {'Average':<10} {'Grade'}")
                print("-" * 60)
                for sid, info in students.items():
                    num_courses = len(info["courses"])
                    avg = calculate_average(students, sid)
                    grade = get_grade(avg) if avg > 0 else "N/A"
                    print(f"{sid:<10} {info['name']:<20} {num_courses:<10} {avg:<10.2f} {grade}")
        
        # Option 3: View Student Details
        elif choice == "3":
            print("\n--- View Student Details ---")
            student_id = input("Enter Student ID: ")
            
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
        
        # Option 4: Add Course
        elif choice == "4":
            print("\n--- Add Course to Student ---")
            student_id = input("Enter Student ID: ")
            
            if student_id not in students:
                print("Error: Student not found!")
            else:
                course_name = input("Enter Course Name: ")
                
                try:
                    marks = int(input("Enter Marks (0-100): "))
                    if add_course(students, student_id, course_name, marks):
                        save_data(students)
                except ValueError:
                    print("Error: Please enter a valid number!")
        
        # Option 5: Delete Student
        elif choice == "5":
            print("\n--- Delete Student ---")
            student_id = input("Enter Student ID to delete: ")
            
            if student_id in students:
                confirm = input(f"Are you sure you want to delete {students[student_id]['name']}? (yes/no): ")
                if confirm.lower() == "yes":
                    if delete_student(students, student_id):
                        save_data(students)
            else:
                print("Error: Student not found!")
        
        # Option 6: Exit
        elif choice == "6":
            print("\nSaving data and exiting...")
            save_data(students)
            print("Goodbye!")
            break
        
        # Invalid choice
        else:
            print("\nInvalid choice! Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()