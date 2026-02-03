from student import Student

students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    students.append(Student(name, roll))
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No students found\n")
    else:
        for i, s in enumerate(students, start=1):
            print(i, s.display())
        print()

def delete_student():
    view_students()
    index = int(input("Enter student number to delete: "))
    if 0 < index <= len(students):
        students.pop(index - 1)
        print("Student deleted successfully!\n")
    else:
        print("Invalid choice\n")

while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        delete_student()
    elif choice == "4":
        break
    else:
        print("Invalid option\n")
