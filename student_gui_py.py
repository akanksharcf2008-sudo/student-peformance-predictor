
import tkinter as tk
from tkinter import messagebox

def predict():
    name = name_entry.get()
    
    try:
        marks = float(marks_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter valid marks!")
        return

    if name == "":
        messagebox.showerror("Error", "Please enter student name!")
        return

    if marks < 0 or marks > 100:
        messagebox.showerror("Error", "Marks must be between 0 and 100!")
        return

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

    output_label.config(
        text=f"Student: {name}\n"
             f"Marks: {marks}\n"
             f"Percentage: {marks}%\n"
             f"Grade: {grade}\n"
             f"Status: {status}\n"
             f"Result: {result}"
    )

def clear():
    name_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)
    output_label.config(text="")

root = tk.Tk()
root.title("Student Performance Predictor")
root.geometry("450x500")
root.configure(bg="#eaf2f8")

heading = tk.Label(
    root,
    text="STUDENT PERFORMANCE PREDICTOR",
    font=("Arial", 16, "bold"),
    bg="#eaf2f8"
)
heading.pack(pady=25)

tk.Label(root, text="Student Name:", bg="#eaf2f8").pack()
name_entry = tk.Entry(root, font=("Arial", 12))
name_entry.pack(pady=8)

tk.Label(root, text="Enter Marks (0-100):", bg="#eaf2f8").pack()
marks_entry = tk.Entry(root, font=("Arial", 12))
marks_entry.pack(pady=8)

tk.Button(
    root, text="Predict Performance",
    command=predict, bg="#2874a6",
    fg="white", font=("Arial", 11, "bold")
).pack(pady=12)

tk.Button(
    root, text="Clear",
    command=clear, bg="#7f8c8d",
    fg="white"
).pack()

output_label = tk.Label(
    root, text="", font=("Arial", 12),
    bg="#eaf2f8", justify="left"
)
output_label.pack(pady=20)

root.mainloop()
