import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import os

from csv_manager import create_csv, mark_attendance
from Calculator import calculate_from_csv
from timetable import get_subjects_for_day, get_all_subjects

import os

CONFIG_FILE = "timetable_path.txt"


def save_timetable_path(path):
    with open(CONFIG_FILE, "w") as f:
        f.write(path)


def load_saved_timetable():

    if not os.path.exists(CONFIG_FILE):
        return None

    with open(CONFIG_FILE, "r") as f:
        path = f.read().strip()

    if os.path.exists(path):
        return path

    return None


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
attendance_file = os.path.join(BASE_DIR, "attendance.csv")

timetable_file = None
saved_path = load_saved_timetable()

if saved_path:
    timetable_file = saved_path


def usn_caps(event):

    text = usn_entry.get()
    pos = usn_entry.index(tk.INSERT)

    usn_entry.delete(0, tk.END)
    usn_entry.insert(0, text.upper())

    usn_entry.icursor(pos)


def get_selected_weekday():

    try:

        day = int(day_var.get())
        month = int(month_var.get())
        year = int(year_var.get())

        date_obj = datetime(year, month, day)

        return date_obj.strftime("%A")

    except:

        messagebox.showerror("Error", "Invalid date")
        return None


def load_subjects_for_date():

    if timetable_file is None:

        messagebox.showerror("Error", "Upload timetable first")
        return

    weekday = get_selected_weekday()

    subjects = get_subjects_for_day(timetable_file, weekday)

    if not subjects:

        messagebox.showinfo("Info", "No classes this day")
        return

    subject_combo["values"] = subjects
    subject_combo.set(subjects[0])


def create_csv_button():

    usn = usn_entry.get().upper()

    if usn == "":
        messagebox.showerror("Error", "Enter USN")
        return

    if timetable_file is None:
        messagebox.showerror("Error", "Upload timetable first")
        return

    subjects = get_all_subjects(timetable_file)

    create_csv()

    messagebox.showinfo("Success", "attendance.csv created")


def handle_attendance():

    usn = usn_entry.get().upper()
    subject = subject_combo.get()
    status = status_var.get()

    date = f"{day_var.get()}-{month_var.get()}-{year_var.get()}"

    if subject == "":
        messagebox.showerror("Error", "Select subject")
        return

    success = mark_attendance(usn, date, subject, status)

    if success:
        messagebox.showinfo("Saved", f"{status} recorded")
    else:
        messagebox.showerror("Error", "Create CSV first")


def show_attendance():

    if not os.path.exists(attendance_file):
        messagebox.showerror("Error", "attendance.csv not found")
        return

    subject = subject_combo.get()

    if subject == "":
        messagebox.showerror("Error", "Select subject")
        return

    data = calculate_from_csv(attendance_file, timetable_file)

    if subject not in data:
        messagebox.showinfo("Info", "No attendance recorded yet")
        return

    info = data[subject]

    result_label.config(
    text=f"""
Subject : {subject}

Classes Attended : {info['present']} / {info['total']}

Attendance Hours : {info['attendance_hours']}

Sick Leave : {info['sick']}

Current Attendance : {info['percentage']} %

Total Planned Classes : {info['planned_total']}

Bunkable Classes Remaining : {info['bunkable_now']}
"""
)

def upload_timetable():

    global timetable_file

    file = filedialog.askopenfilename(
        title="Select Timetable",
        filetypes=[("CSV Files", "*.csv")]
    )

    if file == "":
        return

    timetable_file = file

    save_timetable_path(file)

    messagebox.showinfo("Success", "Timetable uploaded and saved")

today = datetime.now()

default_day = today.strftime("%d")
default_month = today.strftime("%m")
default_year = today.strftime("%Y")


root = tk.Tk()

root.title("Bunk Tracker")

root.geometry("440x720")

root.configure(bg="#F5F7FA")


title = tk.Label(
    root,
    text="BUNK TRACKER",
    font=("Segoe UI", 18, "bold"),
    bg="#4F46E5",
    fg="white",
    pady=10
)

title.pack(fill="x")


student_frame = tk.LabelFrame(
    root,
    text="Student Info",
    padx=15,
    pady=10,
    bg="#F5F7FA"
)

student_frame.pack(padx=20, pady=10, fill="x")


tk.Label(student_frame, text="USN", bg="#F5F7FA").grid(row=0, column=0)

usn_entry = tk.Entry(student_frame, width=25)
usn_entry.grid(row=0, column=1)

usn_entry.bind("<KeyRelease>", usn_caps)


tk.Label(student_frame, text="Subject", bg="#F5F7FA").grid(row=1, column=0)

subject_combo = ttk.Combobox(student_frame, width=22)
subject_combo.grid(row=1, column=1)


date_frame = tk.LabelFrame(
    root,
    text="Date",
    padx=10,
    pady=10,
    bg="#F5F7FA"
)

date_frame.pack(padx=20, pady=10, fill="x")


day_var = tk.StringVar(value=default_day)
month_var = tk.StringVar(value=default_month)
year_var = tk.StringVar(value=default_year)


ttk.Combobox(date_frame, width=5, textvariable=day_var,
values=[f"{i:02d}" for i in range(1, 32)]).grid(row=0, column=0, padx=5)

ttk.Combobox(date_frame, width=5, textvariable=month_var,
values=[f"{i:02d}" for i in range(1, 13)]).grid(row=0, column=1, padx=5)

ttk.Combobox(date_frame, width=8, textvariable=year_var,
values=[str(i) for i in range(2024, 2035)]).grid(row=0, column=2, padx=5)


status_frame = tk.Frame(root, bg="#F5F7FA")
status_frame.pack(pady=10)


status_var = tk.StringVar(value="Present")


tk.Radiobutton(status_frame, text="Present",
variable=status_var, value="Present",
bg="#F5F7FA").pack(side="left", padx=10)

tk.Radiobutton(status_frame, text="Absent",
variable=status_var, value="Absent",
bg="#F5F7FA").pack(side="left", padx=10)

tk.Radiobutton(status_frame, text="Sick Leave",
variable=status_var, value="Sick Leave",
bg="#F5F7FA").pack(side="left", padx=10)


btn_frame = tk.Frame(root, bg="#F5F7FA")
btn_frame.pack(pady=10)


tk.Button(
    btn_frame,
    text="Upload Timetable",
    bg="#3B82F6",
    fg="white",
    width=16,
    command=upload_timetable
).grid(row=0, column=0, padx=10)


tk.Button(
    btn_frame,
    text="Load Classes",
    bg="#6366F1",
    fg="white",
    width=16,
    command=load_subjects_for_date
).grid(row=0, column=1, padx=10)


tk.Button(
    btn_frame,
    text="Create CSV",
    bg="#22C55E",
    fg="white",
    width=16,
    command=create_csv_button
).grid(row=1, column=0, padx=10, pady=5)


tk.Button(
    btn_frame,
    text="Mark Attendance",
    bg="#F59E0B",
    fg="white",
    width=16,
    command=handle_attendance
).grid(row=1, column=1, padx=10, pady=5)


calc_frame = tk.LabelFrame(
    root,
    text="Attendance Calculator",
    padx=10,
    pady=10,
    bg="#F5F7FA"
)

calc_frame.pack(padx=20, pady=10, fill="x")


tk.Button(
    calc_frame,
    text="Show My Data",
    bg="#EF4444",
    fg="white",
    command=show_attendance
).pack(pady=5)


result_label = tk.Label(
    calc_frame,
    text="Attendance data will appear here",
    justify="left",
    bg="#F5F7FA",
    font=("Segoe UI", 10)
)

result_label.pack()


root.mainloop()