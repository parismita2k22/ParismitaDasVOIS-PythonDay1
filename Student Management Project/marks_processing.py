# marks_processing.py
def calculate_average(marks):
    return sum(marks) / len(marks) if marks else 0

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"