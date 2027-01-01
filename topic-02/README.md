# Student Management System

## Description
A menu-driven console application for managing student records. This project demonstrates fundamental Python concepts including Object-Oriented Programming (OOP), functions, lists, dictionaries, loops, conditionals, input handling, type conversion, and error handling.

## Features
- **Add Student**: Register new students with unique ID, name, age, and department
- **View All Students**: Display all registered students in a formatted list
- **Search Student**: Find a student by their ID
- **Update Student**: Modify existing student information (name, age, department)
- **Delete Student**: Remove a student from the system with confirmation
- **Input Validation**: Handles invalid inputs gracefully without crashing
- **Unique ID Enforcement**: Prevents duplicate student IDs
- **Menu-Driven Interface**: Continuous loop until user chooses to exit

## Python Concepts Used
- **Classes and Objects (OOP)**: `Student` class with `__init__` constructor
- **Functions**: Separate functions for each operation (add, view, search, update, delete)
- **Lists**: `students` list to store multiple `Student` objects
- **Dictionaries**: Each `Student` object stores its data in a dictionary (`self.info`)
- **Variables**: Used throughout for storing user input and program state
- **if/elif/else**: Menu selection handling and conditional logic
- **while loops**: Main program loop and input validation loops
- **for loops**: Iterating through students list for search/display
- **input()**: Getting user input from console
- **Type Conversion**: `int()` for age input
- **Error Handling**: `try/except` blocks for `ValueError` handling

## Project Structure
```
ai-ml-journey/
├── topic-01/
│   ├── converter.py
│   └── README.md
└── topic-02/
    ├── student_management.py
    └── README.md
```

## Prerequisites
- Python 3.x installed on your system
- VS Code (or any code editor)
- Basic understanding of running Python scripts

## Instructions for Running in VS Code Terminal

1. **Open the project in VS Code**:
   - Open VS Code
   - File → Open Folder → Select `ai-ml-journey` folder

2. **Open the terminal**:
   - Terminal → New Terminal (or press `Ctrl + `` `)
   - Ensure you're in the `topic-02` directory:
     ```powershell
     cd topic-02
     ```

3. **Run the program**:
   ```powershell
   python student_management.py
   ```

4. **Follow the on-screen menu** to interact with the system.

## Example Interaction

```
Welcome to the Student Management System!

=== Student Management System ===
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit

Select an option (1-6): 1

--- Add Student ---
Enter Student ID: S001
Enter Full Name: Alice Johnson
Enter Age: 20
Enter Department: Computer Science
Student 'Alice Johnson' added successfully!

=== Student Management System ===
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit

Select an option (1-6): 1

--- Add Student ---
Enter Student ID: S002
Enter Full Name: Bob Smith
Enter Age: 22
Enter Department: Mathematics
Student 'Bob Smith' added successfully!

=== Student Management System ===
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit

Select an option (1-6): 2

--- All Students ---
Total students: 2
----------------------------------------
  Student ID: S001
  Full Name: Alice Johnson
  Age: 20
  Department: Computer Science
----------------------------------------
  Student ID: S002
  Full Name: Bob Smith
  Age: 22
  Department: Mathematics
----------------------------------------

=== Student Management System ===
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit

Select an option (1-6): 3

--- Search Student ---
Enter Student ID to search: S001

Student found:
  Student ID: S001
  Full Name: Alice Johnson
  Age: 20
  Department: Computer Science

=== Student Management System ===
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit

Select an option (1-6): 4

--- Update Student ---
Enter Student ID to update: S001

Current information:
  Student ID: S001
  Full Name: Alice Johnson
  Age: 20
  Department: Computer Science

Enter new information (press Enter to keep current value):
Full Name [Alice Johnson]: Alice Johnson-Williams
Age [20]: 21
Department [Computer Science]: Data Science

Student information updated successfully!

=== Student Management System ===
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit

Select an option (1-6): 5

--- Delete Student ---
Enter Student ID to delete: S002
Are you sure you want to delete 'Bob Smith'? (y/n): y
Student 'Bob Smith' deleted successfully!

=== Student Management System ===
1. Add Student
2. View All Students
3. Search Student by ID
4. Update Student
5. Delete Student
6. Exit

Select an option (1-6): 6

Thank you for using the Student Management System. Goodbye!
```

## Current Limitations
1. **In-Memory Storage**: All data is lost when the program exits (no file/database persistence)
2. **Single Session**: Cannot share data between multiple program runs
3. **No Data Export**: Cannot export/import student records
4. **Basic Validation**: Limited input validation (e.g., no email format validation, no ID format enforcement)
5. **No Search by Name/Department**: Can only search by Student ID
6. **Console-Only**: No graphical user interface

---

*This project was built as part of the AI/ML Journey - Topic 02 assignment to practice fundamental Python programming concepts.*