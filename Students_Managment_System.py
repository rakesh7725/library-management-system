 

students = []


def add_students():
    student_name = input("Enter any Name: ")

    student = {
        "name": student_name
    }

    students.append(student)
    print("Student added successfully!")


def view_students():
    if not students:
        print("No students found!")
    else:
        print("\n---- Students List ----")
        for student in students:
            print("Name:", student["name"])


def search_students():
    student_name = input("Enter Student Name to search: ")

    found = False

    for student in students:
        if student["name"].lower() == student_name.lower():
            print("\n--- Student Found ---")
            print("Name:", student["name"])
            found = True
            break

    if not found:
        print("Student not found!")


def update_students():
    student_name = input("Enter student name to update: ")

    for student in students:
        if student["name"] == student_name:
            new_name = input("Enter new name: ")

            student["name"] = new_name

            print("Student updated successfully!")
            return

    print("Student not found!")


def delete_students():
    student_name = input("Enter student name to delete: ")

    for student in students:
        if student["name"] == student_name:
            students.remove(student)

            print("Student deleted successfully!")
            return

    print("Student not found!")


while True:
    print("\n----- Student Management System -----")
    print("1. Add Students")
    print("2. View Students")
    print("3. Search Students")
    print("4. Update Students")
    print("5. Delete Students")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_students()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_students()

    elif choice == "4":
        update_students()

    elif choice == "5":
        delete_students()

    elif choice == "6":
        print("Exit program")
        exit()

    else:
        print("Invalid choice!")
