# Student Information System

students = []  # This will act as our array


# ========== FUNCTIONS ==========

def display_menu():
    print("\n===== STUDENT INFORMATION SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")


def get_valid_id():
    while True:
        student_id = input("Enter Student ID (numbers only): ")
        if student_id.isdigit():
            return student_id
        else:
            print("Invalid input! ID must be numeric.")


def get_valid_name():
    while True:
        name = input("Enter Student Name: ")
        if name.replace(" ", "").isalpha():
            return name
        else:
            print("Invalid input! Name must contain letters only.")


def get_valid_age():
    while True:
        age = input("Enter Age: ")
        if age.isdigit() and 0 < int(age) < 120:
            return int(age)
        else:
            print("Invalid age! Enter a valid number.")


# ========== CRUD OPERATIONS ==========

def add_student():
    print("\n--- Add Student ---")
    student_id = get_valid_id()

    # Check if ID already exists
    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = get_valid_name()
    age = get_valid_age()

    student = {
        "id": student_id,
        "name": name,
        "age": age
    }

    students.append(student)
    print("Student added successfully!")


def view_students():
    print("\n--- Student List ---")
    if not students:
        print("No students found.")
        return

    for i, student in enumerate(students, start=1):
        print(f"{i}. ID: {student['id']}, Name: {student['name']}, Age: {student['age']}")


def search_student():
    print("\n--- Search Student ---")
    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print(f"Found: ID: {student['id']}, Name: {student['name']}, Age: {student['age']}")
            return

    print("Student not found.")


def update_student():
    print("\n--- Update Student ---")
    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:
            print("Leave blank to keep current value.")

            new_name = input(f"New Name ({student['name']}): ")
            new_age = input(f"New Age ({student['age']}): ")

            if new_name:
                if new_name.replace(" ", "").isalpha():
                    student["name"] = new_name
                else:
                    print("Invalid name. Keeping old value.")

            if new_age:
                if new_age.isdigit() and 0 < int(new_age) < 120:
                    student["age"] = int(new_age)
                else:
                    print("Invalid age. Keeping old value.")

            print("Student updated successfully!")
            return

    print("Student not found.")


def delete_student():
    print("\n--- Delete Student ---")
    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")


# ========== MAIN PROGRAM LOOP ==========

def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please select from 1-6.")


# Run the program
if __name__ == "__main__":
    main()