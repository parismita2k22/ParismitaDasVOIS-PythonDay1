students = {
    "Alok": {"Math": 95, "Science": 88, "English": 92},
    "Karan": {"Math": 72, "Science": 65, "English": 70},
    "Riya": {"Math": 85, "Science": 80, "English": 78},
    "Rohan": {"Math": 55, "Science": 60, "English": 58},
    "Tanisha": {"Math": 99, "Science": 94, "English": 96}
}
def calculate_average(marks):
    return sum(marks.values()) / len(marks)

def assign_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "Fail"

top_student = None
top_avg = 0

print("Student Results:\n")
for name, subjects in students.items():
    avg = calculate_average(subjects)
    grade = assign_grade(avg)
    print(f"Name: {name}, Average: {avg:.2f}, Grade: {grade}")

    if avg > top_avg:
        top_avg = avg
        top_student = name

print("\nTop Scorer----")
print(f"Name: {top_student}, Average: {top_avg:.2f}")

