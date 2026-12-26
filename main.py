
print("================================")
print("   STUDENT PERFORMANCE SYSTEM")
print("================================")

students = []

total = int(input("Enter number of students: "))

for i in range(total):

    print("\nStudent", i + 1)

    name = input("Enter student name: ")

    marks = float(input("Enter marks (0-100): "))

    if marks < 0 or marks > 100:
        print("Invalid marks! Try again.")
        continue

    percentage = marks

    if marks >= 80:
        grade = "A"
        result = "Excellent Performance"
    elif marks >= 60:
        grade = "B"
        result = "Good Performance"
    elif marks >= 40:
        grade = "C"
        result = "Average Performance"
    else:
        grade = "D"
        result = "Needs Improvement"

    status = "Pass" if marks >= 40 else "Fail"

    students.append({
        "name": name,
        "marks": marks,
        "percentage": percentage,
        "grade": grade,
        "status": status
    })

    print("\n----- STUDENT REPORT -----")
    print("Name:", name)
    print("Marks:", marks)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)
    print("Status:", status)
    print("Result:", result)

if students:
    topper = max(students, key=lambda x: x["marks"])

    print("\n===== CLASS SUMMARY =====")
    print("Total students:", len(students))
    print("Class Topper:", topper["name"])
    print("Highest Marks:", topper["marks"])
