def get_valid_mark(subject_name):
    while True:
        mark = float(input(f"{subject_name} mark: "))
        if mark >= 0 and mark <= 100:
            return mark  
        else:
            print("Error: Mark must be between 0 and 100. Try again.")


def calculate_average(marks):
    total = 0
    for key in marks:
        total = total + marks[key]
    
    average = total / len(marks)
    return average


def get_status(average):
    if average >= 50:
        return "Pass"
    else:
        return "Fail"
    

def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    elif average >= 50:
        return "E"
    else:
        return "F"
    

def print_student_report(student):
    print("Name:", student['name'])
    print("ID:", student['id'])
    print("Average:", student['average'])
    print("Status:", student['status'])
    print("Grade:", student['grade'] + "\n")


def find_top_student(students):
    if len(students) == 0:
        print("No students registered in the system yet.")
        return

    top_student = students[0]
    
    for student in students:
        if student['average'] > top_student['average']:
            top_student = student
            
    print("\n===== Top Student =====")
    print("Name:", top_student['name'])
    print("ID:", top_student['id'])
    print("Average:", top_student['average'])
    print("Grade:", top_student['grade'])


def print_failed_students(students):
    print("== Fail Stud ==")
    failed = False
            