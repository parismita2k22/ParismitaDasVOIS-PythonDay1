# report_generation.py
from marks_processing import calculate_average, calculate_grade

def generate_report(student, fee):
    avg_marks = calculate_average(student.marks)
    grade = calculate_grade(avg_marks)
    attendance = student.get_attendance()
    fee_details = fee.get_fee_details()

    report = f"""
    Student Report:
    {student.get_details()}
    Average Marks: {avg_marks}
    Grade: {grade}
    Attendance: {attendance}
    Fee Status: {fee_details}
    """
    return report


