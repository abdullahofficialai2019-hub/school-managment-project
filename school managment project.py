print("============================== School Managment System ==============================")




print("==== Student Registration ====")

student_name=input("Enter Your Name:")
student_id=int(input("Enter Your Id:"))
student_age=int(input("Enter Your Age:"))
student_class=int(input("Enter Your class:"))
student_marks=int(input("Enter Your marks:"))
student_father=input("Enter Your father name:")
student_city=input("Enter Your city:")

print(" ==== Student Details ==== ")

print("Student name:",student_name,)
print("Student id:",student_id)
print("Student Age:",student_age)
print("Student class:",student_class)
print("Student Marks:",student_marks)
print("student_father:",student_father)
print("student_city:",student_city)

print("Registration Successfulled")

print("=== Admission Result ===")
if student_age < 5:
    print("Not Eligible")
elif student_age > 5 and student_marks >= 50:
    print("Admission Approved")
else:
    print("Admission rejected")    

print("=== Student Fee Managment ===")    

Total_fee=int(input((("Enter Total fee:"))))
Paid_fee=int(input("Enter Paid Fee:"))

remaining_fee=Total_fee-Paid_fee
print("Remaining fee:",remaining_fee)

if Paid_fee > Total_fee:
    print("Invalid payment")


if remaining_fee == 0:
    print("Fee Paid")

else:
    print("Fee Pending")

print("=== Student Attendance Managment ===")    

total_school_days=int(input("Enter Total school days:"))
present_days=int(input("Enter Present days:"))

absent_days=total_school_days-present_days
print("Absent days:",absent_days)


attendance_percentage=(present_days/total_school_days)*100
print("Attendance percentage",attendance_percentage)

if attendance_percentage > 90:
    status="Excellent Attendance"

elif attendance_percentage > 75:
    status="Good attendance" 

elif attendance_percentage > 60:
    status="Average attendance"

else:
    status="poor attendance"

print("=== Student Attendance report ===")    

print("Student_name:",student_name)
print("Student_id:",student_id)
print("Total school days:",total_school_days)
print("Total present days:",present_days)
print("Total absent days:",absent_days)    

print("Attendance:",attendance_percentage,"%")
print("Status:",status)

print("=== Student Result Managment & Result ===")

english_marks=int(input("Enter Your English marks:"))
math_marks=int(input("Enter Your math marks:"))
Computer_marks=int(input("Enter Your Computer marks:"))
chemistry_marks=int(input("Enter Your Chemistry marks:"))
physics_marks=int(input("Enter Your Physics marks:"))
urdu_marks=int(input("Enter Your Urdu marks:"))

total_marks=english_marks+math_marks+Computer_marks+chemistry_marks+physics_marks+urdu_marks
print("Total marks:",total_marks)

percentage=(total_marks/600)*100
print("Precentage:",percentage)

if percentage >= 90:
    grade="A+"

elif percentage >= 80:
    grade="A"

elif percentage >= 70:
    grade="B"

elif percentage >= 60:
    grade="C"  

elif percentage >= 50:
    grade="D"

else:
    grade="Fail"  

if percentage >=50:
    result_status="Pass"
else:
    result_status="Fail"
  
print("=== Student Result ===")    

print("Student Name:",student_name)
print("Student Id:",student_id)

print("English marks:",english_marks)
print("Math marks:",math_marks)
print("Computer Marks:",Computer_marks)
print("Chemistry marks:",chemistry_marks)
print("physics marks:",physics_marks)
print("Urdu marks:",urdu_marks)

print("Total marks:",total_marks)
print("Percentage:",percentage)
print("Grade:",grade)
print("Result Status:",result_status)

if english_marks > 100 or english_marks < 0 or math_marks > 100 or math_marks < 0 or Computer_marks > 100 or Computer_marks < 0 or chemistry_marks > 100 or chemistry_marks < 0 or physics_marks > 100 or physics_marks < 0 or urdu_marks > 100 or urdu_marks < 0:
    print("Invalid Marks")  

print("=== Multiple Student result system ===")   

for i in range(5):

    print("\nStudent", i + 1)

    student_name = input("Enter Your name: ")
    student_id = input("Enter Your ID: ")

    english = int(input("Enter English marks: "))
    urdu = int(input("Enter Urdu marks: "))
    math = int(input("Enter Math marks: "))
    chemistry = int(input("Enter Chemistry marks: "))
    physics = int(input("Enter Physics marks: "))
    computer = int(input("Enter Computer marks: "))

    total_marks = english + urdu + math + chemistry + physics + computer

    print("Total marks:", total_marks)

    percentage = (total_marks / 600) * 100

    print("Percentage:", percentage)

    if percentage >= 90:
        grade = "A*"

    elif percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 50:
        grade = "D"

    elif percentage >= 40:
        grade = "E"

    else:
        grade = "Fail"

    print("\n===== Student Result =====")

    print("Student no:", i + 1)
    print("Student name:", student_name)
    print("Student ID:", student_id)

    print("English marks:", english)
    print("Urdu marks:", urdu)
    print("Math marks:", math)
    print("Chemistry marks:", chemistry)
    print("Physics marks:", physics)
    print("Computer marks:", computer)

    print("Total marks:", total_marks)
    print("Percentage:", percentage)
    print("Grade:", grade)


print("=== Student Record Managment ===")

student=[]

for i in range(3):

    print("Student:",i+1)

    student_name=input("Enter Your Name:")
    student_id=int(input("Enter Your id:"))
    student_age=int(input("Enter Your Age:"))
    student_class=int(input("Enter Your Class:"))

    total_marks=int(input("Enter Your Total Marks:"))
    obtained_marks=int(input("Enter Your obtained marks:"))

    percentage=(obtained_marks/total_marks)*100
    print("Percentage:",percentage)

    if percentage >= 90:
        grade = "A+"

    elif percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 50:
        grade = "D"

    else:
        grade = "Fail"

    student= {
        "Student name:":student_name,
        "Student id:":student_id,
        "Student Class:":student_class,
        "Student age:":student_age,
        "total marks:":total_marks,
        "obtained marks:":obtained_marks,
        "percentage:":percentage,
        "grade:":grade
    }    

    student.append(student)

    print("\n===== All Students Record =====")

    for student in student:
        print("Student name:",student["name"])
        print("Student id:",student["id"])
        print("Student Class:",student["class"])
        print("Student age:",student["age"])
        print("total marks:",student["total marks"])
        print("Obtained marks:",student["obtained marks"])
        print("Percentage:",student["percentage"])
        print("Grade:",student["grade"])


        print("Total Students:",len(student))


print=("=== Student record managment ===")

students=[]

for i in range(3):

    print("Students:",i + 1)

    student_name=input("Enter Your Name:")
    student_id=int(input("Enter Your id:"))
    student_age=int(input("Enter Your Age:"))
    student_class=int(input("Enter Your Class:"))

    total_marks=int(input("Enter Your Total marks:"))
    obtained_marks=int(input("Enter Your Obtained marks:"))

    percentage=(obtained_marks/total_marks)*100
    print("Percentage:",percentage)

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "Fail"

        student={
            "Student name:":student_name,
            "Student id:":student_id,
            "student_class:":student_class,
            "student_age:":student_age,
            "total marks:":total_marks,
            "obtained marks:":obtained_marks,
            "percentage:":round(percentage,2) ,
            "grade:":grade
            }

        students.append(student)

        print("\n ==== Students Added Successfully ====")

print("\n ==== Search Students ====")

search_id=int(input("Enter Student id to search:"))

found=False

for student in students:

    if student["student id:"]==search_id:

        print("\n === Student Found ===")

        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Class:", student["class"])
        print("Age:", student["age"])
        print("Total Marks:", student["total_marks"])
        print("Obtained Marks:", student["obtained_marks"])
        print("Percentage:", student["percentage"])
        print("Grade:", student["grade"])

        found=True

        break

    if found==False:
        print("Student not found")


print("\n ==== Update Student Record ====")

students = []

# ADD STUDENTS

for i in range(3):

    print("\n===== STUDENT", i + 1, "=====")

    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    student_class = input("Enter Class: ")
    age = int(input("Enter Age: "))

    total_marks = int(input("Enter Total Marks: "))
    obtained_marks = int(input("Enter Obtained Marks: "))

    percentage = (obtained_marks / total_marks) * 100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    student = {
        "Student name:":student_name,
        "Student id:":student_id,
        "student class:":student_class,
        "student age:":student_age,
        "total marks:":total_marks,
        "obtained marks:":obtained_marks,
        "percentage:":round(percentage,2) ,
        "grade:":grade    
    }

    students.append(student)

    print("Student Added Successfully!")

print("\n=== Update student Record ===")

serach_id=int(input("Enter Student id to update:"))

found=False

for student in students:

    if student["Student id:"] == serach_id:
        found = True

        print("\nStudent Found!")
        print("Name:", student["Student name:"])

        print("\n1. Update Name")
        print("2. Update Class")
        print("3. Update Age")
        print("4. Update Marks")

        choice = input("Enter Your choice:")

        if choice == 1:
            student["Student name:"]= input("Enter new name:")

        elif choice == 2:
            student["Student class:"]=input("Enter new class:")

        elif choice == 3:
            student["student age:"]=input("Enter new age:")

        elif choice == 4:
            student["obtained marks:"]=int(input("Enter new obtained marks:"))    

            percentage = (
                student["obtained_marks"] /student["total_marks"]) * 100

            student["percentage:"]=round(percentage,2)

        if percentage >= 90:
                student["grade"] = "A+"
        elif percentage >= 80:
                student["grade"] = "A"
        elif percentage >= 70:
                student["grade"] = "B"
        elif percentage >= 60:
                student["grade"] = "C"
        elif percentage >= 50:
                student["grade"] = "D"
        else:
                student["grade"] = "F"

    else:
        print("Invalid Choice!")

        if choice in [1,2,3,4]:
            print("Student Record Updated Successfully")

        break


    print("\n===== ALL STUDENT RECORDS =====")

for student in students:

    print("ID:", student["id"])
    print("Name:", student["name"])
    print("Class:", student["class"])
    print("Age:", student["age"])
    print("Total Marks:", student["total_marks"])
    print("Obtained Marks:", student["obtained_marks"])
    print("Percentage:", student["percentage"])
    print("Grade:", student["grade"])

    

print("=== Delete Student record Managmnt ===")    

students = []

for i in range(3):

    print("\nStudent:", i +1)

    student_name=input("Enter Your Name:")
    student_id=int(input("Enter Your id:"))
    student_age=int(input("Enter Your Age:"))
    student_class=int(input("Enter Your class:"))

    total_marks=int(input("Enter Total marks:"))
    obtained_marks=int(input("Enter Obtained marks:"))

    percentage=(obtained_marks/total_marks)*100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "Fail"

        student = {
        "Student name:": student_name,
        "Student id:": student_id,
        "Student class:": student_class,
        "Student age:": student_age,
        "Total marks:": total_marks,
        "Obtained marks:": obtained_marks,
        "Percentage:": round(percentage, 2),
        "grade:": grade
    }

    students.append(student)

    print("\n === Student Added Successfully ===")

delete_id=int(input("Enter Student id to delete:"))

found=False

for student in students:

    if student["id"]==delete_id:

        print("Student Found!")
        print("Student Name:",student["Student name:"])

        confirm=input("Are You Sure (yes/no)").lower()

        if confirm=="yes":
            students.remove(student)
            print("Student deleted successfully!")

        else:
            print("\n Deletion Cancelled")

            found=True

            break

        if found==False:
            print("Student Record not found!")

print("\n===== REMAINING STUDENT RECORDS =====")

for student in students:

    print("Student Name:", student["Student name:"])
    print("Student id:", student["Student id:"])
    print("Class:", student["Student class:"])
    print("Age:", student["Student age:"])
    print("Percentage:", student["Percentage:"])
    print("Grade:", student["grade:"])

    print("\n Total Student remaining:",len(students))



print("\n=== Complete School Dashboard & Class-wise Ranking ===")

students = []

number_of_students = int(input("How many students: "))

for i in range(number_of_students):

    print("\nStudent:", i + 1)

    student_name = input("Enter Student name: ")
    student_id = input("Enter Student ID: ")
    student_class = input("Enter Class: ")
    student_age = int(input("Enter Age: "))

    total_marks = int(input("Enter Total Marks: "))
    obtained_marks = int(input("Enter Obtained Marks: "))

    if total_marks <= 0 or obtained_marks < 0 or obtained_marks > total_marks:
        print("Invalid marks! Student not added.")
        continue

    percentage = (obtained_marks / total_marks) * 100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "Fail"

    student = {
        "name": student_name,
        "id": student_id,
        "class": student_class,
        "age": student_age,
        "total_marks": total_marks,
        "obtained_marks": obtained_marks,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    students.append(student)

    print("\n=== Student Added Successfully ===")


print("\n====== School Dashboard ======")

total_students = len(students)

passed_students = 0
failed_students = 0

percentages = []

for student in students:

    percentage = student["percentage"]

    percentages.append(percentage)

    if percentage >= 50:
        passed_students += 1
    else:
        failed_students += 1


if total_students > 0:

    average_percentage = sum(percentages) / total_students

    highest_percentage = max(percentages)

    lowest_percentage = min(percentages)

    print("Total Students:", total_students)
    print("Passed Students:", passed_students)
    print("Failed Students:", failed_students)

    print("Average Percentage:",
          round(average_percentage, 2), "%")

    print("Highest Percentage:", highest_percentage, "%")
    print("Lowest Percentage:", lowest_percentage, "%")

else:

    print("No Student Records Available!")


print("\n========== CLASS-WISE RANKING ==========")

classes = []

for student in students:

    if student["class"] not in classes:

        classes.append(student["class"])


for class_name in classes:

    class_students = []

    for student in students:

        if student["class"] == class_name:

            class_students.append(student)


    class_students.sort(
        key=lambda x: x["percentage"],
        reverse=True
    )

    print("\n========== CLASS", class_name, "RANKING ==========")

    for position, student in enumerate(class_students, start=1):

        if position == 1:
            rank = "1st Position"

        elif position == 2:
            rank = "2nd Position"

        elif position == 3:
            rank = "3rd Position"

        else:
            rank = str(position) + "th Position"

        print("\nPosition:", rank)
        print("Student Name:", student["name"])
        print("Student ID:", student["id"])
        print("Percentage:", student["percentage"], "%")
        print("Grade:", student["grade"])


print("\n===== DASHBOARD COMPLETED =====")



print("\n === Main menu system ===")

students = []



def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"




def add_student(students):

    print("\n========== ADD STUDENT ==========")

    student_name = input("Enter Student Name: ")
    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    student_class = input("Enter Class: ")
    student_age = int(input("Enter Age: "))

    total_marks = int(input("Enter Total Marks: "))
    obtained_marks = int(input("Enter Obtained Marks: "))

    if total_marks <= 0 or obtained_marks < 0 or obtained_marks > total_marks:
        print("Invalid Marks!")
        return

    percentage = (obtained_marks / total_marks) * 100

    grade = calculate_grade(percentage)

    student = {
        "name": student_name,
        "id": student_id,
        "class": student_class,
        "age": student_age,
        "total_marks": total_marks,
        "obtained_marks": obtained_marks,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    students.append(student)

    print("\nStudent Added Successfully!")


def view_students(students):

    print("\n========== ALL STUDENTS ==========")

    if len(students) == 0:
        print("No Student Records Available!")
        return

    for student in students:

        print("\nStudent Name:", student["name"])
        print("Student ID:", student["id"])
        print("Class:", student["class"])
        print("Age:", student["age"])
        print("Total Marks:", student["total_marks"])
        print("Obtained Marks:", student["obtained_marks"])
        print("Percentage:", student["percentage"], "%")
        print("Grade:", student["grade"])


def search_student(students):

    print("\n========== SEARCH STUDENT ==========")

    search_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found!")

            print("Name:", student["name"])
            print("ID:", student["id"])
            print("Class:", student["class"])
            print("Age:", student["age"])
            print("Percentage:", student["percentage"], "%")
            print("Grade:", student["grade"])

            return

    print("Student Not Found!")



def update_student(students):

    print("\n========== UPDATE STUDENT ==========")

    search_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found!")

            student["name"] = input("Enter New Name: ")
            student["class"] = input("Enter New Class: ")
            student["age"] = int(input("Enter New Age: "))

            student["total_marks"] = int(input("Enter New Total Marks: "))
            student["obtained_marks"] = int(input("Enter New Obtained Marks: "))

            if (student["total_marks"] <= 0 or
                student["obtained_marks"] < 0 or
                student["obtained_marks"] > student["total_marks"]):

                print("Invalid Marks! Update cancelled.")
                return

            percentage = (
                student["obtained_marks"] /
                student["total_marks"]
            ) * 100

            student["percentage"] = round(percentage, 2)

            student["grade"] = calculate_grade(percentage)

            print("\nStudent Updated Successfully!")

            return

    print("Student Not Found!")



def delete_student(students):

    print("\n========== DELETE STUDENT ==========")

    search_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == search_id:

            students.remove(student)

            print("Student Deleted Successfully!")

            return

    print("Student Not Found!")



def school_dashboard(students):

    print("\n========== SCHOOL DASHBOARD ==========")

    total_students = len(students)

    if total_students == 0:

        print("No Student Records Available!")
        return

    passed_students = 0
    failed_students = 0

    percentages = []

    for student in students:

        percentage = student["percentage"]

        percentages.append(percentage)

        if percentage >= 50:
            passed_students += 1
        else:
            failed_students += 1

    average_percentage = sum(percentages) / total_students

    highest_percentage = max(percentages)
    lowest_percentage = min(percentages)

    print("Total Students:", total_students)
    print("Passed Students:", passed_students)
    print("Failed Students:", failed_students)

    print("Average Percentage:",
          round(average_percentage, 2), "%")

    print("Highest Percentage:", highest_percentage, "%")
    print("Lowest Percentage:", lowest_percentage, "%")



def class_wise_ranking(students):

    print("\n========== CLASS-WISE RANKING ==========")

    if len(students) == 0:

        print("No Student Records Available!")
        return

    classes = []

    for student in students:

        if student["class"] not in classes:

            classes.append(student["class"])

    for class_name in classes:

        class_students = []

        for student in students:

            if student["class"] == class_name:

                class_students.append(student)

        class_students.sort(
            key=lambda x: x["percentage"],
            reverse=True
        )

        print("\n========== CLASS", class_name, "RANKING ==========")

        for position, student in enumerate(class_students, start=1):

            if position == 1:
                rank = "1st Position"

            elif position == 2:
                rank = "2nd Position"

            elif position == 3:
                rank = "3rd Position"

            else:
                rank = str(position) + "th Position"

            print("\nPosition:", rank)
            print("Student Name:", student["name"])
            print("Student ID:", student["id"])
            print("Percentage:", student["percentage"], "%")
            print("Grade:", student["grade"])



def main_menu():

    while True:

        print("\n===================================")
        print("   STUDENT RESULT MANAGEMENT SYSTEM")
        print("===================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. School Dashboard")
        print("7. Class-wise Ranking")
        print("8. Exit")

        print("===================================")

        choice = input("Enter Your Choice (1-8): ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            school_dashboard(students)

        elif choice == "7":
            class_wise_ranking(students)

        elif choice == "8":

            print("\nThank You For Using School Management System!")

            break

        else:

            print("\nInvalid Choice! Please Select 1-8.")


main_menu()

print("=== json File handling ===")

import json




FILE_NAME = "students.json"


def save_students(students):

    with open(FILE_NAME, "w") as file:

        json.dump(students, file, indent=4)

    print("Data Saved Successfully!")


def load_students():

    try:

        with open(FILE_NAME, "r") as file:

            students = json.load(file)

            print("Student Records Loaded Successfully!")

            return students

    except FileNotFoundError:

        print("No Previous Records Found. Starting New File.")

        return []

    except json.JSONDecodeError:

        print("JSON File Is Empty Or Invalid. Starting Empty.")

        return []




def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"



def add_student(students):

    print("\n========== ADD STUDENT ==========")

    student_name = input("Enter Student Name: ")
    student_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("Student ID Already Exists!")
            return

    student_class = input("Enter Class: ")
    student_age = int(input("Enter Age: "))

    total_marks = int(input("Enter Total Marks: "))
    obtained_marks = int(input("Enter Obtained Marks: "))

    if (total_marks <= 0 or
        obtained_marks < 0 or
        obtained_marks > total_marks):

        print("Invalid Marks!")
        return

    percentage = (obtained_marks / total_marks) * 100

    grade = calculate_grade(percentage)

    student = {

        "name": student_name,
        "id": student_id,
        "class": student_class,
        "age": student_age,
        "total_marks": total_marks,
        "obtained_marks": obtained_marks,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    students.append(student)

    save_students(students)

    print("Student Added Successfully!")



def view_students(students):

    print("\n========== ALL STUDENTS ==========")

    if len(students) == 0:

        print("No Student Records Available!")
        return

    for student in students:

        print("\nStudent Name:", student["name"])
        print("Student ID:", student["id"])
        print("Class:", student["class"])
        print("Age:", student["age"])
        print("Total Marks:", student["total_marks"])
        print("Obtained Marks:", student["obtained_marks"])
        print("Percentage:", student["percentage"], "%")
        print("Grade:", student["grade"])


def search_student(students):

    print("\n========== SEARCH STUDENT ==========")

    search_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found!")

            print("Name:", student["name"])
            print("ID:", student["id"])
            print("Class:", student["class"])
            print("Age:", student["age"])
            print("Percentage:", student["percentage"], "%")
            print("Grade:", student["grade"])

            return

    print("Student Not Found!")




def update_student(students):

    print("\n========== UPDATE STUDENT ==========")

    search_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == search_id:

            print("\nStudent Found!")

            new_name = input("Enter New Name: ")
            new_class = input("Enter New Class: ")
            new_age = int(input("Enter New Age: "))

            new_total = int(input("Enter New Total Marks: "))
            new_obtained = int(input("Enter New Obtained Marks: "))

            if (new_total <= 0 or
                new_obtained < 0 or
                new_obtained > new_total):

                print("Invalid Marks! Update Cancelled.")
                return

            percentage = (new_obtained / new_total) * 100

            student["name"] = new_name
            student["class"] = new_class
            student["age"] = new_age
            student["total_marks"] = new_total
            student["obtained_marks"] = new_obtained
            student["percentage"] = round(percentage, 2)
            student["grade"] = calculate_grade(percentage)

            save_students(students)

            print("Student Updated Successfully!")

            return

    print("Student Not Found!")

def delete_student(students):

    print("\n========== DELETE STUDENT ==========")

    search_id = input("Enter Student ID: ")

    for student in students:

        if student["id"] == search_id:

            students.remove(student)

            save_students(students)

            print("Student Deleted Successfully!")

            return

    print("Student Not Found!")



def school_dashboard(students):

    print("\n========== SCHOOL DASHBOARD ==========")

    total_students = len(students)

    if total_students == 0:

        print("No Student Records Available!")
        return

    passed_students = 0
    failed_students = 0

    percentages = []

    for student in students:

        percentage = student["percentage"]

        percentages.append(percentage)

        if percentage >= 50:
            passed_students += 1
        else:
            failed_students += 1

    average_percentage = sum(percentages) / total_students

    highest_percentage = max(percentages)
    lowest_percentage = min(percentages)

    print("Total Students:", total_students)
    print("Passed Students:", passed_students)
    print("Failed Students:", failed_students)

    print("Average Percentage:",
          round(average_percentage, 2), "%")

    print("Highest Percentage:", highest_percentage, "%")
    print("Lowest Percentage:", lowest_percentage, "%")

def class_wise_ranking(students):

    print("\n========== CLASS-WISE RANKING ==========")

    if len(students) == 0:

        print("No Student Records Available!")
        return

    classes = []

    for student in students:

        if student["class"] not in classes:

            classes.append(student["class"])

    for class_name in classes:

        class_students = []

        for student in students:

            if student["class"] == class_name:

                class_students.append(student)

        class_students.sort(
            key=lambda x: x["percentage"],
            reverse=True
        )

        print("\n========== CLASS", class_name, "RANKING ==========")

        for position, student in enumerate(class_students, start=1):

            if position == 1:
                rank = "1st Position"

            elif position == 2:
                rank = "2nd Position"

            elif position == 3:
                rank = "3rd Position"

            else:
                rank = str(position) + "th Position"

            print("\nPosition:", rank)
            print("Student Name:", student["name"])
            print("Student ID:", student["id"])
            print("Percentage:", student["percentage"], "%")
            print("Grade:", student["grade"])



def main_menu(students):

    while True:

        print("\n===================================")
        print(" STUDENT RESULT MANAGEMENT SYSTEM")
        print("===================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. School Dashboard")
        print("7. Class-wise Ranking")
        print("8. Exit")

        print("===================================")

        choice = input("Enter Your Choice (1-8): ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            school_dashboard(students)

        elif choice == "7":
            class_wise_ranking(students)

        elif choice == "8":

            print("\nThank You For Using School Management System!")

            break

        else:

            print("Invalid Choice! Please Select 1-8.")



students = load_students()

main_menu(students)


print("\n=============== Error handling and final testing ================")


import json

FILE_NAME = "students.json"


def get_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty. Try again.")


def get_number(prompt, minimum=None):
    while True:
        try:
            value = int(input(prompt))

            if minimum is not None and value < minimum:
                print(f"Enter a number greater than or equal to {minimum}.")
                continue

            return value

        except ValueError:
            print("Invalid input! Please enter a number.")


def save_students(students):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)

        print("Data saved successfully!")
        return True

    except OSError as error:
        print("File saving error:", error)
        return False


def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            students = json.load(file)

            if not isinstance(students, list):
                print("Invalid data format. Starting with empty records.")
                return []

            print("Student records loaded successfully!")
            return students

    except FileNotFoundError:
        print("No previous records found. Starting a new file.")
        return []

    except json.JSONDecodeError:
        print("JSON file is invalid or empty. Starting with empty records.")
        return []

    except OSError as error:
        print("File reading error:", error)
        return []



def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"



def add_student(students):

    print("\n===== ADD STUDENT =====")

    name = get_text("Enter Student Name: ")
    student_id = get_text("Enter Student ID: ")

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    student_class = get_text("Enter Class: ")
    age = get_number("Enter Age: ", 1)

    total_marks = get_number("Enter Total Marks: ", 1)
    obtained_marks = get_number("Enter Obtained Marks: ", 0)

    if obtained_marks > total_marks:
        print("Obtained marks cannot be greater than total marks!")
        return

    percentage = (obtained_marks / total_marks) * 100
    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "id": student_id,
        "class": student_class,
        "age": age,
        "total_marks": total_marks,
        "obtained_marks": obtained_marks,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


def view_students(students):

    print("\n===== ALL STUDENTS =====")

    if not students:
        print("No student records available.")
        return

    for student in students:

        print("------------------------")
        print("Name:", student["name"])
        print("ID:", student["id"])
        print("Class:", student["class"])
        print("Age:", student["age"])
        print("Obtained Marks:", student["obtained_marks"])
        print("Total Marks:", student["total_marks"])
        print("Percentage:", student["percentage"], "%")
        print("Grade:", student["grade"])



def search_student(students):

    print("\n===== SEARCH STUDENT =====")

    student_id = get_text("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("Student Found!")
            print("Name:", student["name"])
            print("Class:", student["class"])
            print("Percentage:", student["percentage"])
            print("Grade:", student["grade"])
            return

    print("Student not found!")



def update_student(students):

    print("\n===== UPDATE STUDENT =====")

    student_id = get_text("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            print("Student Found!")
            print("Enter the new details:")

            # Collect all new values first
            name = get_text("New Name: ")
            student_class = get_text("New Class: ")
            age = get_number("New Age: ", 1)

            total_marks = get_number("New Total Marks: ", 1)
            obtained_marks = get_number("New Obtained Marks: ", 0)

            if obtained_marks > total_marks:
                print("Obtained marks cannot exceed total marks.")
                return

            percentage = (obtained_marks / total_marks) * 100
            grade = calculate_grade(percentage)

            # Update only after validation
            student["name"] = name
            student["class"] = student_class
            student["age"] = age
            student["total_marks"] = total_marks
            student["obtained_marks"] = obtained_marks
            student["percentage"] = round(percentage, 2)
            student["grade"] = grade

            save_students(students)

            print("Student updated successfully!")
            return

    print("Student not found!")




def delete_student(students):

    print("\n===== DELETE STUDENT =====")

    student_id = get_text("Enter Student ID: ")

    for student in students:

        if student["id"] == student_id:

            students.remove(student)
            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found!")



def school_dashboard(students):

    print("\n===== SCHOOL DASHBOARD =====")

    if not students:
        print("No student data available.")
        return

    total_students = len(students)

    passed = 0
    failed = 0
    total_percentage = 0

    for student in students:

        percentage = student["percentage"]
        total_percentage += percentage

        if percentage >= 50:
            passed += 1
        else:
            failed += 1

    average = total_percentage / total_students

    highest = max(students, key=lambda x: x["percentage"])
    lowest = min(students, key=lambda x: x["percentage"])

    print("Total Students:", total_students)
    print("Passed Students:", passed)
    print("Failed Students:", failed)
    print("Class Average:", round(average, 2), "%")

    print("Highest Scorer:", highest["name"])
    print("Highest Percentage:", highest["percentage"], "%")

    print("Lowest Scorer:", lowest["name"])
    print("Lowest Percentage:", lowest["percentage"], "%")



def class_wise_ranking(students):

    print("\n===== CLASS-WISE RANKING =====")

    if not students:
        print("No student records available.")
        return

    classes = set(student["class"] for student in students)

    for class_name in sorted(classes):

        print("\nClass:", class_name)

        class_students = [
            student for student in students
            if student["class"] == class_name
        ]

        class_students.sort(
            key=lambda x: x["percentage"],
            reverse=True
        )

        for rank, student in enumerate(class_students, start=1):

            print(
                rank,
                student["name"],
                "-",
                student["percentage"],
                "%"
            )


def main_menu(students):

    while True:

        print("\n================================")
        print("   STUDENT RESULT MANAGEMENT")
        print("================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. School Dashboard")
        print("7. Class-Wise Ranking")
        print("8. Exit")

        choice = get_number("Enter Your Choice: ", 1)

        if choice == 1:
            add_student(students)

        elif choice == 2:
            view_students(students)

        elif choice == 3:
            search_student(students)

        elif choice == 4:
            update_student(students)

        elif choice == 5:
            delete_student(students)

        elif choice == 6:
            school_dashboard(students)

        elif choice == 7:
            class_wise_ranking(students)

        elif choice == 8:
            print("Thank you for using our system!")
            break

        else:
            print("Invalid choice! Select between 1 and 8.")


if __name__ == "__main__":

    students = load_students()

    main_menu(students)

print("\n=================== Project Has been ended ===================")    


