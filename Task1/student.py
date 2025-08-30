import os

FILENAME = "students.txt"

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "Fail"

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = []
    for i in range(1, 4):
        mark = int(input(f"Enter Marks of Subject {i}: "))
        marks.append(mark)

    # Save in file
    with open(FILENAME, "a") as f:
        f.write(f"{roll}|{name}|{marks[0]}|{marks[1]}|{marks[2]}\n")
    print("✅ Student added successfully!\n")

def view_students():
    if not os.path.exists(FILENAME):
        print("⚠️ No records found!\n")
        return

    with open(FILENAME, "r") as f:
        print("\n--- Student Records ---")
        for line in f:
            data = line.strip().split("|")
            roll, name = data[0], data[1]
            marks = list(map(int, data[2:]))
            avg = sum(marks) / 3
            grade = calculate_grade(avg)
            print(f"Roll No: {roll}, Name: {name}, Marks: {marks}, Avg: {avg:.2f}, Grade: {grade}")
        print()

def search_student():
    roll_no = input("Enter Roll No to search: ")
    found = False

    if not os.path.exists(FILENAME):
        print("⚠️ No records found!\n")
        return

    with open(FILENAME, "r") as f:
        for line in f:
            data = line.strip().split("|")
            if data[0] == roll_no:
                marks = list(map(int, data[2:]))
                avg = sum(marks) / 3
                grade = calculate_grade(avg)
                print(f"\n✅ Student Found!")
                print(f"Roll No: {data[0]}, Name: {data[1]}, Marks: {marks}, Avg: {avg:.2f}, Grade: {grade}\n")
                found = True
                break

    if not found:
        print("❌ Student not found!\n")

def menu():
    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by Roll No")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Try again.\n")

# Run the program
menu()
