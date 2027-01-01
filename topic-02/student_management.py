class Student:
    """A class to represent a student with their information stored in a dictionary."""
    
    def __init__(self, student_id, full_name, age, department):
        """Initialize a Student object with the given attributes."""
        # Store all student information in a single dictionary
        self.info = {
            "student_id": student_id,
            "full_name": full_name,
            "age": age,
            "department": department
        }
    
    def get_id(self):
        """Return the student's ID from the dictionary."""
        return self.info["student_id"]
    
    def get_name(self):
        """Return the student's name from the dictionary."""
        return self.info["full_name"]
    
    def get_age(self):
        """Return the student's age from the dictionary."""
        return self.info["age"]
    
    def get_department(self):
        """Return the student's department from the dictionary."""
        return self.info["department"]
    
    def update_info(self, full_name=None, age=None, department=None):
        """Update student information in the dictionary."""
        if full_name is not None:
            self.info["full_name"] = full_name
        if age is not None:
            self.info["age"] = age
        if department is not None:
            self.info["department"] = department
    
    def display(self):
        """Display student information retrieved from the dictionary."""
        print(f"  Student ID: {self.info['student_id']}")
        print(f"  Full Name: {self.info['full_name']}")
        print(f"  Age: {self.info['age']}")
        print(f"  Department: {self.info['department']}")


def display_menu():
    """Display the main menu options."""
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by ID")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def add_student(students):
    """Add a new student to the list."""
    print("\n--- Add Student ---")
    
    # Get student ID and check for uniqueness
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    
    # Check if ID already exists (access through dictionary)
    for student in students:
        if student.get_id() == student_id:
            print(f"Error: Student with ID '{student_id}' already exists.")
            return
    
    # Get full name
    full_name = input("Enter Full Name: ").strip()
    if not full_name:
        print("Error: Full name cannot be empty.")
        return
    
    # Get age with validation
    while True:
        try:
            age = int(input("Enter Age: "))
            if age <= 0:
                print("Error: Age must be a positive number.")
                continue
            break
        except ValueError:
            print("Error: Please enter a valid number for age.")
    
    # Get department
    department = input("Enter Department: ").strip()
    if not department:
        print("Error: Department cannot be empty.")
        return
    
    # Create Student object and add to list
    new_student = Student(student_id, full_name, age, department)
    students.append(new_student)
    print(f"Student '{full_name}' added successfully!")


def view_all_students(students):
    """Display all students in the system."""
    print("\n--- All Students ---")
    
    if not students:
        print("No students registered yet.")
        return
    
    print(f"Total students: {len(students)}")
    print("-" * 40)
    
    for student in students:
        student.display()
        print("-" * 40)


def search_student(students):
    """Search for a student by ID."""
    print("\n--- Search Student ---")
    
    if not students:
        print("No students registered yet.")
        return
    
    student_id = input("Enter Student ID to search: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    
    for student in students:
        if student.get_id() == student_id:
            print("\nStudent found:")
            student.display()
            return
    
    print(f"No student found with ID '{student_id}'.")


def update_student(students):
    """Update an existing student's information."""
    print("\n--- Update Student ---")
    
    if not students:
        print("No students registered yet.")
        return
    
    student_id = input("Enter Student ID to update: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    
    # Find the student
    student_to_update = None
    for student in students:
        if student.get_id() == student_id:
            student_to_update = student
            break
    
    if not student_to_update:
        print(f"No student found with ID '{student_id}'.")
        return
    
    print("\nCurrent information:")
    student_to_update.display()
    
    print("\nEnter new information (press Enter to keep current value):")
    
    # Get new full name
    new_name = input(f"Full Name [{student_to_update.get_name()}]: ").strip()
    
    # Get new age
    new_age = None
    while True:
        age_input = input(f"Age [{student_to_update.get_age()}]: ").strip()
        if not age_input:
            break
        try:
            new_age = int(age_input)
            if new_age <= 0:
                print("Error: Age must be a positive number.")
                continue
            break
        except ValueError:
            print("Error: Please enter a valid number for age.")
    
    # Get new department
    new_dept = input(f"Department [{student_to_update.get_department()}]: ").strip()
    
    # Update the student
    student_to_update.update_info(
        full_name=new_name if new_name else None,
        age=new_age,
        department=new_dept if new_dept else None
    )
    
    print("Student information updated successfully!")


def delete_student(students):
    """Delete a student from the system."""
    print("\n--- Delete Student ---")
    
    if not students:
        print("No students registered yet.")
        return
    
    student_id = input("Enter Student ID to delete: ").strip()
    if not student_id:
        print("Error: Student ID cannot be empty.")
        return
    
    # Find the student index
    student_index = -1
    for i, student in enumerate(students):
        if student.get_id() == student_id:
            student_index = i
            break
    
    if student_index == -1:
        print(f"No student found with ID '{student_id}'.")
        return
    
    # Confirm deletion
    student_name = students[student_index].get_name()
    confirm = input(f"Are you sure you want to delete '{student_name}'? (y/n): ").strip().lower()
    
    if confirm == 'y' or confirm == 'yes':
        deleted_student = students.pop(student_index)
        print(f"Student '{deleted_student.get_name()}' deleted successfully!")
    else:
        print("Deletion cancelled.")


def main():
    """Main function to run the Student Management System."""
    # List to store Student objects
    students = []
    
    print("Welcome to the Student Management System!")
    
    while True:
        display_menu()
        choice = input("\nSelect an option (1-6): ").strip()
        
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("\nThank you for using the Student Management System.")
            break
        else:
            print("Invalid selection. Please choose 1, 2, 3, 4, 5, or 6.")


if __name__ == "__main__":
    main()