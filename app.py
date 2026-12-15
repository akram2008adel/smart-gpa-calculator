
import tkinter as tk
from tkinter import ttk, messagebox

grade_points = {
    "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0,
    "B-": 2.7, "C+": 2.3,
    "C": 2.0, "D": 1.0, "F": 0.0
}

def calculate():
    total_points = 0
    total_credits = 0

    try:
        for grade, credit in entries:
            hours = int(credit.get())

            if hours <= 0:
                raise ValueError

            total_points += grade_points[grade.get()] * hours
            total_credits += hours

        gpa = total_points / total_credits
        result.config(text=f"{gpa:.2f} / 4.00")

        if gpa >= 3.5:
            status.config(
                text="Scholarship target achieved!",
                fg="#4ade80"
            )
        else:
            status.config(
                text="Below scholarship target",
                fg="#f87171"
            )

    except (ValueError, KeyError):
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid grades and credit hours."
        )

def reset():
    for grade, credit in entries:
        grade.set("A")
        credit.delete(0, tk.END)
        credit.insert(0, "3")

    result.config(text="0.00 / 4.00")
    status.config(text="")


root = tk.Tk()
root.title("Smart GPA Calculator")
root.geometry("650x550")
root.configure(bg="#0f172a")

tk.Label(
    root,
    text="SMART GPA CALCULATOR",
    font=("Segoe UI", 22, "bold"),
    bg="#0f172a",
    fg="#60a5fa"
).pack(pady=20)

tk.Label(
    root,
    text="Academic Performance Dashboard",
    bg="#0f172a",
    fg="white",
    font=("Segoe UI", 11)
).pack()

frame = tk.Frame(root, bg="#0f172a")
frame.pack(pady=25)

headers = ["Course", "Grade", "Credits"]

for i, header in enumerate(headers):
    tk.Label(
        frame, text=header,
        bg="#0f172a", fg="white",
        font=("Segoe UI", 11, "bold")
    ).grid(row=0, column=i, padx=15, pady=8)

entries = []

for i in range(4):
    name = tk.Entry(frame, width=23)
    name.insert(0, f"Course {i + 1}")
    name.grid(row=i+1, column=0, padx=10, pady=8)

    grade = ttk.Combobox(
        frame,
        values=list(grade_points.keys()),
        width=8,
        state="readonly"
    )
    grade.set("A")
    grade.grid(row=i+1, column=1)

    credit = tk.Entry(frame, width=8)
    credit.insert(0, "3")
    credit.grid(row=i+1, column=2)

    entries.append((grade, credit))

result = tk.Label(
    root,
    text="0.00 / 4.00",
    font=("Segoe UI", 32, "bold"),
    bg="#0f172a",
    fg="#60a5fa"
)
result.pack()

status = tk.Label(
    root,
    text="",
    bg="#0f172a",
    font=("Segoe UI", 12)
)
status.pack(pady=8)

tk.Button(
    root,
    text="Calculate GPA",
    command=calculate,
    bg="#2563eb",
    fg="white",
    font=("Segoe UI", 12, "bold"),
    width=22
).pack(pady=5)

tk.Button(
    root,
    text="Reset",
    command=reset,
    bg="#334155",
    fg="white",
    width=22
).pack(pady=5)

tk.Label(
    root,
    text="Developed by Akram Adel Rashad",
    bg="#0f172a",
    fg="#94a3b8"
).pack(side="bottom", pady=15)

root.mainloop()
