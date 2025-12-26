# attendance_management.py
import datetime

def mark_attendance(student, status):
    student.update_attendance(status)
    date = datetime.date.today()
    print(f"Attendance marked for {student.name} on {date}: {status}")
