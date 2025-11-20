# Name : Riyansh Sharma
# Roll no. : 2501730447
# Course: Programming for Problem Solving Using Python
# Assignment: GradeBook Analyzer (Assignment – 2)


def show_menu():
    print("\n===== GradeBook Analyzer =====")
    print("1. Enter student data manually")
    print("2. Load data from CSV file")
    print("3. Show results and analysis")
    print("4. Exit")
    print("--------------------------------")


# TASK 2 : DATA ENTRY (Simple Python)

def man_input():
    marks = {}
    count = int(input("How many students? "))

    for _ in range(count):
        name = input("Enter student name: ")
        score = int(input("Enter marks: "))
        marks[name] = score

    return marks


def csv_input():
    marks = {}
    filename = input("Enter CSV file name (example: data.csv): ")

    try:
        file = open(filename, "r")
        for line in file:
            line = line.strip()
            if line == "":
                continue
            name, score = line.split(",")
            marks[name] = int(score)
        file.close()
        print("CSV loaded successfully!")
    except:
        print("Error: Could not open the file!")

    return marks


# TASK 3 : STATISTICAL FUNCTIONS

def cal_avg(marks):
    total = sum(marks.values())
    return total / len(marks)


def cal_median(marks):
    numbers = list(marks.values())
    numbers.sort()
    n = len(numbers)

    if n % 2 == 1:         # odd count
        return numbers[n // 2]
    else:                 # even count
        mid1 = numbers[n // 2 - 1]
        mid2 = numbers[n // 2]
        return (mid1 + mid2) / 2


def find_max(marks):
    return max(marks.values())


def find_min(marks):
    return min(marks.values())


# TASK 4 : GRADE ASSIGNMENT

def assign_grades(marks):
    grades = {}

    for name, score in marks.items():
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"

        grades[name] = grade

    return grades


# TASK 5 : PASS / FAIL FILTER

def pass_fail_filter(marks):
    passed = [name for name, score in marks.items() if score >= 40]
    failed = [name for name, score in marks.items() if score < 40]
    return passed, failed


# TASK 6 : DISPLAY TABLE & SUMMARY

def show_table(marks, grades):
    print("\nName\tMarks\tGrade")
    print("-------------------------------")
    for name in marks:
        print(f"{name}\t{marks[name]}\t{grades[name]}")
    print("-------------------------------")


# MAIN PROGRAM LOOP

marks = {}

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        marks = man_input()

    elif choice == "2":
        marks = csv_input()

    elif choice == "3":
        if marks == {}:
            print("No student data found! Please add data first.")
            continue

        grades = assign_grades(marks)
        passed, failed = pass_fail_filter(marks)

        avg = cal_avg(marks)
        med = cal_median(marks)
        highest = find_max(marks)
        lowest = find_min(marks)

        show_table(marks, grades)

        print("\n===== Analysis Summary =====")
        print("Average Marks:", avg)
        print("Median Marks:", med)
        print("Highest Marks:", highest)
        print("Lowest Marks:", lowest)
        print("Passed Students:", passed)
        print("Failed Students:", failed)
        print("----------------------------")

    elif choice == "4":
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice! Try again.")