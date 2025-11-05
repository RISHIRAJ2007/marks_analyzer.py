# Name: Rishi Raj
# Roll No: 2501840017
# Date: 05-Nov-2025
# Title: Student Marks Analyzer

print("------ Student Marks Analyzer ------")

students = {}

n = int(input("Enter number of students: "))
for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    marks = float(input("Enter marks: "))
    students[name] = marks

print("\nName\tMarks\tGrade\tResult")
print("---------------------------------")

total = 0
pass_count = 0

for name, marks in students.items():
    # Grade logic
    if marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    elif marks >= 60:
        grade = "D"
    else:
        grade = "F"

    # Pass/Fail
    result = "Pass" if marks >= 40 else "Fail"
    if marks >= 40:
        pass_count += 1
    total += marks

    print(f"{name}\t{marks}\t{grade}\t{result}")

# Average & Summary
avg = total / n
fail_count = n - pass_count

print("\n------ Summary ------")
print("Top Score:", max(students.values()))
print("Average Marks:", round(avg, 2))
print("Passed:", pass_count, " | Failed:", fail_count)
