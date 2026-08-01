#Student List Operations - Add a new student - Remove a student - Display all students
students = []
while True:
    print("1. Add")
    print("2. Remove")
    print("3. Display")
    print("4. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        name = input("Enter student name: ")
        students.append(name)
    elif ch == 2:
        name = input("Enter student name: ")
        students.remove(name)
    elif ch == 3:
        print(students)
    elif ch == 4:
        break