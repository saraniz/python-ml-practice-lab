name = ""
id = ""
maths = 0
science = 0
english = 0

def input_student():
    name = str(input("Enter your name:"))
    id = str(input("Enter id:"))
    maths = int(input("Enter marks for Maths:"))
    science = int(input("Enter marks for Science:"))
    english = int(input("Enter marks for English:"))

    return name, id, maths, science, english

def calculate_average(maths, science, english):
    total_marks = maths + science + english
    average = total_marks / 3

    return average, total_marks

def determine_grade(average):
    if average >= 75:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"

def main():
    print("Welcome to Student Grade Tracker")
    print("Please enter the student details:")

    name, id, maths, science, english = input_student()
    average, total_marks = calculate_average(maths, science, english)
    grade = determine_grade(average)

    print(f'Student name is {name}')
    print(f'{name}s id is {id}')
    print(f'Marks for Maths is {maths}')
    print(f'Marks for Science is {science}')
    print(f'Marks for English is {english}')

    print(f'{name}s total marks is {total_marks}')
    print(f'{name}s average marks is {average}')
    print(f'{name}s grade is {grade}')

main()

