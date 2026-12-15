import csv
import os

FILE_NAME = "Dstudents.csv"
FIELDS = ["ID", "Name", "Class", "Marks"]

# Create the file with headers at the very start
file = open(FILE_NAME, "a", newline="")
file.close()

file = open(FILE_NAME, "r", newline="")
first_line = file.readline()
file.close()

if first_line == "":
    file = open(FILE_NAME, "w", newline="")
    writer = csv.writer(file)
    writer.writerow(FIELDS)
    file.close()

while True:
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. Update Student")
    print("3. View Students")
    
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # 1. ADD STUDENT
    if choice == "1":
        students = []
        file = open(FILE_NAME, "r", newline="")
        reader = csv.reader(file)
        for row in reader:
            students.append(row)
        file.close()

        student_id = input("Enter Student ID: ")
        exists = False

        for s in students:
            if s[0] == student_id:
                exists = True

        if exists == True:
            print("A student with this ID already exists.")
        else:
            name = input("Enter Name: ")
            student_class = input("Enter Class: ")
            marks = input("Enter Marks: ")

            file = open(FILE_NAME, "a", newline="")
            writer = csv.writer(file)
            writer.writerow([student_id, name, student_class, marks])
            file.close()
            print("Student added and saved to sheet successfully!")

    # 2. UPDATE STUDENT
    elif choice == "2":
        students = []
        file = open(FILE_NAME, "r", newline="")
        reader = csv.reader(file)
        for row in reader:
            students.append(row)
        file.close()

        student_id = input("Enter Student ID to update: ")
        found = False

        for s in students:
            if s[0] == student_id and s[0] != "ID":
                found = True
                new_name = input("Enter new Name (" + s[1] + "): ")
                if new_name != "":
                    s[1] = new_name

                new_class = input("Enter new Class (" + s[2] + "): ")
                if new_class != "":
                    s[2] = new_class

                new_marks = input("Enter new Marks (" + s[3] + "): ")
                if new_marks != "":
                    s[3] = new_marks

        if found == True:
            file = open(FILE_NAME, "w", newline="")
            writer = csv.writer(file)
            writer.writerows(students)
            file.close()
            print("Student record updated in sheet!")
        else:
            print("Student ID not found.")

    # 3. VIEW STUDENTS
    elif choice == "3":
        students = []
        file = open(FILE_NAME, "r", newline="")
        reader = csv.reader(file)
        for row in reader:
            students.append(row)
        file.close()

        print("\n--- Student Records ---")
        if students == [FIELDS]:
            print("No records found.")
        else:
            for s in students:
                if s[0] != "ID":
                    print("ID:", s[0], "| Name:", s[1], "| Class:", s[2], "| Marks:", s[3])

        print("\nOpening records in WPS Office...")
        os.startfile(FILE_NAME)

    # 4. DELETE STUDENT
    elif choice == "4":
        students = []
        file = open(FILE_NAME, "r", newline="")
        reader = csv.reader(file)
        for row in reader:
            students.append(row)
        file.close()

        student_id = input("Enter Student ID to delete: ")
        new_students = []
        found = False

        for s in students:
            if s[0] == student_id and s[0] != "ID":
                found = True
            else:
                new_students.append(s)

        if found == True:
            file = open(FILE_NAME, "w", newline="")
            writer = csv.writer(file)
            writer.writerows(new_students)
            file.close()
            print("Student deleted from sheet!")
        else:
            print("Student ID not found.")

    # 5. EXIT
    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please enter 1-5.")
