import json
FILE_NAME = 'student_marks.json'
def student_id():
    student_id_input = input("Enter student id: ") 
    try:
        with open(FILE_NAME, 'a') as file:
            file.write(student_id_input + "\n")
            print(f"student id {student_id_input} added successfully.")
    except ValueError:
                print("Invalid input. Please enter a valid student id.")
def student_name():
    student_name_input = input("Enter student name: ")
    try:
        with open(FILE_NAME, 'a') as file:
            file.write(student_name_input + "\n")
            print(f"student name {student_name_input} added successfully.")
    except ValueError:
                print("Invalid input. Please enter a valid student name atleast three characters .")
def subject():
    subject_input = input("Enter subject: ")
    try:
        with open(FILE_NAME, 'a') as file:
            file.write(subject_input + "\n")
            print(f"subject {subject_input} added successfully.")
    except ValueError:
                print("Invalid input. Please enter a valid subject name.")
def marks():
    marks_input = input(int("Enter marks: "))
    try:
        with open(FILE_NAME, 'a') as file:
            file.write(marks_input + "\n")
            print(f"marks {marks_input} added successfully.")
    except ValueError:
                print("Invalid input. Please enter valid marks between 0 and 100.")
def add_student_mark():
    student_marks = {}
    student_name_input = input("Enter student name: ")
    marks_input = input(int("Enter marks: "))
    student_marks[student_name_input] = marks_input
    try:
        with open(FILE_NAME, 'w') as file:
            json.dump(student_marks, file)
            print(f"Student {student_name_input} with marks {marks_input} added successfully.")
    except ValueError:
                print("Invalid input. Please enter valid data.")   
def add_student_mark():
    student_marks = {}
    student_name_input = input("Enter student name: ")
    marks_input = input(int("Enter marks: "))
    student_marks[student_name_input] = marks_input
    try:
        with open(FILE_NAME, 'w') as file:
            json.dump(student_marks, file)
            print(f"Student {student_name_input} with marks {marks_input} added successfully.")
    except ValueError:
                print("Invalid input. Please enter valid data.")         
def report_card(student_marks, student_name):
    if student_name in student_marks:
        marks = student_marks[student_name]
        print(f"Report Card for {student_name}:")
        print(f"Marks: {marks}")
    else:
        print(f"No marks found for {student_name}.")
def top_subject(student_marks):
    if student_marks:
        top_student = max(student_marks, key=student_marks.get)
        top_marks = student_marks[top_student]
        print(f"Top Student: {top_student} with marks {top_marks}")
    else:
        print("No student marks available.")
def delete_student(student_marks, student_name):
    if student_name in student_marks:
        del student_marks[student_name]
        print(f"Student {student_name} deleted successfully.")
    else:
        print(f"No marks found for {student_name}.")
while True:
    print("Welcome to Student Marks Management System")
    print("1. student id")
    print("2. student name")
    print("3. subject")
    print("4. add student mark")
    print("5.report card")
    print("6. top subject")
    print("7. delete student")
    print("8. exit")
    choice = input("chooce option: ")
    if choice == "1":
        student_id()
    elif choice == "2":
        student_name()
    elif choice == "3": 
        subject()
    elif choice == "4":
        marks()
    elif choice == "5":        
            student_name_input = input("Enter student name for report card: ")  
            report_card(marks, student_name_input)
    elif choice == "6":
        top_subject(marks)
    elif choice == "7":
        student_name_input = input("Enter student name to delete: ")
        delete_student(marks, student_name_input)
    elif choice == "8":
        print("Good bye!!!.")
        break
else:
     print("Invalid choice. Please select a valid option.")












