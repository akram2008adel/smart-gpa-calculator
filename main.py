
# Smart GPA Calculator
# Developed by Akram Adel Rashad

def calculate_gpa(total_points, total_credits):
    return total_points / total_credits


grade_points = {
    "A": 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B": 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C": 2.0,
    "D": 1.0,
    "F": 0.0
}

total_points = 0
total_credits = 0

print("=== SMART GPA CALCULATOR ===")

number = int(input("Number of courses: "))

for i in range(number):
    print(f"\nCourse {i + 1}")

    name = input("Course name: ")
    grade = input("Letter grade: ").upper()
    credits = int(input("Credit hours: "))

    if grade not in grade_points or credits <= 0:
        print("Invalid grade or credit hours.")
        continue

    total_points += grade_points[grade] * credits
    total_credits += credits

if total_credits > 0:
    gpa = calculate_gpa(total_points, total_credits)

    print(f"\nYour GPA: {gpa:.2f}/4.00")

    if gpa >= 3.5:
        print("Scholarship target achieved!")
    else:
        print("Below the scholarship target.")

else:
    print("No valid courses entered.")
