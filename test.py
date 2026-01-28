from storage import load_data, save_data
from student import *

students = load_data()

# Add a student
add_student(students, "S001", "John")

# Add courses
add_course(students, "S001", "Math", 85)
add_course(students, "S001", "English", 90)
add_course(students, "S001", "Science", 88)

# Calculate average
avg = calculate_average(students, "S001")
print(f"Average: {avg}")

# Get grade
grade = get_grade(avg)
print(f"Grade: {grade}")

# Save
save_data(students)

# Print final result
print("\nFinal data:")
print(students)