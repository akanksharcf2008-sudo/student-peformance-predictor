print("STUDENT PERFORMANCE PREDICTOR")
name=input("Enter student name: ")
marks=float(input("Enter marks (0-100): ")
if marks >=80:
  result= "Excellent Performance"
elif marks >=60:
  result= "Good Performance"
elif marks >=40:
  result= "Average Performance"
else:
  result= "Needs Improvement"
print("\nStudent Name:", name)
print("Marks:", marks)
print("Result:", result)
