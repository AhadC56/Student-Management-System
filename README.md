# Student Management System

A command-line application to manage students, courses, and academic records with persistent storage.

## Features

- Add new students with unique ID
- Update student records
- Delete student records
- Assign courses to students
- Add marks for each course
- Calculate average and grade
- Search students by ID or name
- Persist data using JSON file

## Requirements

- Python 3.6 or higher
- No external libraries required

## Installation

1. Clone or download this repository
2. Navigate to the project directory
3. Run the program:
```bash
   python main.py
```

## File Structure
```
student_management_system/
├── main.py       # Entry point & menu handling
├── student.py    # Student class and related logic
├── storage.py    # JSON read/write operations
├── utils.py      # Helper functions (validation, formatting)
├── students.json # Data storage (created automatically)
└── README.md     # Project description and usage
```

## Usage

### Adding a Student
1. Select option 1 from the menu
2. Enter Student ID (format: S001, S002, etc.)
3. Enter student name
4. Student is saved automatically

### Updating a Student
1. Select option 2
2. Enter Student ID
3. Enter new name

### Adding Courses
1. Select option 6
2. Enter Student ID
3. Enter course name and marks (0-100)

### Viewing Students
- Option 4: View all students in a table format
- Option 5: View detailed information for a specific student

### Searching Students
1. Select option 7
2. Choose search by ID or by name
3. Enter search criteria

### Deleting Students
1. Select option 3
2. Enter Student ID
3. Confirm deletion

## Grading System

- **A**: 90-100
- **B**: 80-89
- **C**: 70-79
- **D**: 60-69
- **F**: Below 60

## Data Persistence

All student data is automatically saved to `students.json` after each operation. The data persists between program runs.

## Input Validation

- Student IDs must start with 'S' followed by numbers (e.g., S001)
- Marks must be between 0 and 100
- Names cannot be empty
- Duplicate student IDs are not allowed

## Error Handling

The program includes error handling for:
- Invalid input formats
- Non-existent student IDs
- File read/write errors
- Invalid menu choices

## Author

Ahad

## License

This project is for educational purposes.
```

---

## ✅ Complete Checklist

Your project now has:

- ✅ Add new students with unique ID
- ✅ Update student records
- ✅ Delete student records
- ✅ Assign courses to students
- ✅ Add marks for each course
- ✅ Calculate average and grade
- ✅ Search students by ID or name
- ✅ Persist data using JSON file
- ✅ Input validation and error handling
- ✅ Modular programming (4 files)
- ✅ README documentation

---

## 🧪 Final Testing Steps

Test each feature:
```
1. Add student S001 named "John Doe"
2. Add courses: Math (85), English (90), Science (88)
3. View all students - check table appears
4. View student details for S001 - check average and grade
5. Search by ID "S001" - should find John
6. Search by name "John" - should find John
7. Update S001 name to "John Smith"
8. Add another student S002 named "Sarah"
9. Delete S002 (with confirmation)
10. Exit and restart - S001 should still be there
11. Try invalid inputs:
    - Student ID "001" (should reject)
    - Marks "150" (should reject)
    - Empty name (should reject)