# main.py

from student_functions import Student
from attendance_management import mark_attendance
from fee_management import Fee
from report_generation import generate_report

def main():
    print("===== STUDENT MANAGEMENT SYSTEM =====")

    # Student basic details
    student_id = int(input("Enter Student ID: "))
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    gender = input("Enter Student Gender: ")

    student = Student(student_id, name, age, gender)

    # Marks input
    subjects = int(input("Enter number of subjects: "))
    for i in range(subjects):
        mark = float(input(f"Enter marks for subject {i + 1}: "))
        student.add_marks(mark)

    # Attendance input
    days = int(input("Enter total number of attendance days: "))
    for i in range(days):
        while True:
            status = input(f"Day {i + 1} (present/absent): ").lower()
            if status == "present" or status == "absent":
                mark_attendance(student, status)
                break
            else:
                print("Invalid input! Please enter 'present' or 'absent'.")
    # Fee details
    total_fee = float(input("Enter total fee amount: "))
    fee = Fee(total_fee)

    while True:
        pay = input("Do you want to pay fee? (yes/no): ").lower()
        if pay == "yes":
            amount = float(input("Enter amount to pay: "))
            fee.pay_fee(amount)
        else:
            break

    # Generate report
    print("\n===== STUDENT REPORT =====")
    report = generate_report(student, fee)
    print(report)

    # Module properties
    print("\n===== MODULE INFO =====")
    print("Module Name:", __name__)
    print("File Name:", __file__)
    print("Module Dictionary:", list(globals().keys()))

if __name__ == "__main__":
    main()
