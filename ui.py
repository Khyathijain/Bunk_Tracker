
import tkinter as tk
from tkinter import ttk, messagebox
from csv_manager import create_csv, mark_attendance
from Calculator import calculate_from_csv


subjects_data = {
    "1": ["BExxxx101","BExxxx102","BExxxx103","BExxxx104","BExxxx108","BExxxx155","BExxxx156"],
    "2": ["BExxxx201","BExxxx202","BExxxx203","BExxxx204","BExxxx208","BExxxx255","BExxxx256"],
    "3": ["BExxxx301","BExxxx302","BExxxx303","BExxxx304","BExxxx308","BExxxx355","BExxxx356"],
    "4": ["BExxxx401","BExxxx402","BExxxx403","BExxxx404","BExxxx408","BExxxx455","BExxxx456"],
    "5": ["BExxxx501","BExxxx502","BExxxx503","BExxxx504","BExxxx508","BExxxx555","BExxxx556"],
    "6": ["BExxxx601","BExxxx602","BExxxx603","BExxxx604","BExxxx608","BExxxx655","BExxxx656"],
    "7": ["BExxxx701","BExxxx702","BExxxx703","BExxxx704","BExxxx708","BExxxx755","BExxxx756"],
}


# ---------- SUBJECT UPDATE ----------
def update_subjects(event):
    sem = sem_combo.get()
    subject_combo["values"] = subjects_data.get(sem, [])
    subject_combo.set("")


# ---------- AUTO CAPS ----------
def usn_caps(event):
    current = usn_entry.get()
    pos = usn_entry.index(tk.INSERT)

    usn_entry.delete(0, tk.END)
    usn_entry.insert(0, current.upper())

    usn_entry.icursor(pos)


# ---------- CREATE CSV ----------
def create_csv_button():

    usn = usn_entry.get().upper()
    sem = sem_combo.get()

    if usn == "" or sem == "":
        messagebox.showerror("Error", "Enter USN and Semester")
        return

    create_csv(usn, sem)

    messagebox.showinfo("Success", "CSV Created")


# ---------- MARK ATTENDANCE ----------
def handle_attendance():

    usn = usn_entry.get().upper()
    date = f"{day_var.get()}-{month_var.get()}-{year_var.get()}"
    subject = subject_combo.get()
    status = status_var.get()

    if usn == "":
        messagebox.showerror("Error", "Enter USN")
        return

    if subject == "":
        messagebox.showerror("Error", "Select Subject")
        return

    if day_var.get()=="" or month_var.get()=="" or year_var.get()=="":
        messagebox.showerror("Error", "Select Date")
        return

    success = mark_attendance(usn,date,subject,status)

    if success:
        messagebox.showinfo("Saved",f"{status} marked for {subject}")
    else:
        messagebox.showerror("Error","Create CSV first")


# ---------- CALCULATOR ----------
def show_attendance():

    subject = subject_combo.get()

    if subject == "":
        messagebox.showerror("Error","Select Subject")
        return

    try:
        data = calculate_from_csv("attendance.csv")
    except:
        messagebox.showerror("Error","attendance.csv not found")
        return

    if subject not in data:
        messagebox.showinfo("Info","No attendance recorded yet")
        return

    info = data[subject]

    try:
        total_classes = int(total_class_entry.get())
    except:
        messagebox.showerror("Error","Enter total classes planned")
        return

    hours_passed = info["total"]
    present = info["present"]

    bunk_future = int((present*100/75) - total_classes)

    if bunk_future < 0:
        bunk_future = 0

    result_label.config(
        text=f"""
Subject : {subject}

Attended : {present}/{hours_passed}

Sick Leave : {info.get('sick',0)}

Current Attendance : {info['percentage']} %

Bunkable Classes Now : {info['bunkable']}

Estimated Bunkable (till {total_classes}) : {bunk_future}
"""
    )


# ---------- WINDOW ----------
root = tk.Tk()
root.title("Bunk Tracker")
root.geometry("450x620")
root.configure(bg="#F5F7FA")


# ---------- TITLE ----------
title = tk.Label(
    root,
    text="BUNK TRACKER",
    font=("Segoe UI",18,"bold"),
    bg="#4F46E5",
    fg="white",
    pady=10
)

title.pack(fill="x")


# ---------- STUDENT FRAME ----------
student_frame = tk.LabelFrame(
    root,
    text="Student Info",
    padx=15,
    pady=10,
    bg="#F5F7FA"
)

student_frame.pack(padx=20,pady=10,fill="x")


tk.Label(student_frame,text="USN",bg="#F5F7FA").grid(row=0,column=0,sticky="w")

usn_entry = tk.Entry(student_frame,width=25)
usn_entry.grid(row=0,column=1,pady=5)
usn_entry.bind("<KeyRelease>",usn_caps)


tk.Label(student_frame,text="Semester",bg="#F5F7FA").grid(row=1,column=0,sticky="w")

sem_combo = ttk.Combobox(student_frame,width=22,
values=list(subjects_data.keys()))

sem_combo.grid(row=1,column=1,pady=5)
sem_combo.bind("<<ComboboxSelected>>",update_subjects)


tk.Label(student_frame,text="Subject",bg="#F5F7FA").grid(row=2,column=0,sticky="w")

subject_combo = ttk.Combobox(student_frame,width=22)

subject_combo.grid(row=2,column=1,pady=5)


# ---------- DATE FRAME ----------
date_frame = tk.LabelFrame(
    root,
    text="Date",
    padx=10,
    pady=10,
    bg="#F5F7FA"
)

date_frame.pack(padx=20,pady=10,fill="x")


day_var=tk.StringVar()
month_var=tk.StringVar()
year_var=tk.StringVar()

ttk.Combobox(date_frame,width=5,textvariable=day_var,
values=[f"{i:02d}" for i in range(1,32)]).grid(row=0,column=0,padx=5)

ttk.Combobox(date_frame,width=5,textvariable=month_var,
values=[f"{i:02d}" for i in range(1,13)]).grid(row=0,column=1,padx=5)

ttk.Combobox(date_frame,width=8,textvariable=year_var,
values=[str(i) for i in range(2020,2035)]).grid(row=0,column=2,padx=5)


# ---------- STATUS ----------
status_frame = tk.Frame(root,bg="#F5F7FA")

status_frame.pack(pady=10)

status_var = tk.StringVar(value="Present")

tk.Radiobutton(status_frame,text="Present",
variable=status_var,value="Present",
bg="#F5F7FA").pack(side="left",padx=10)

tk.Radiobutton(status_frame,text="Absent",
variable=status_var,value="Absent",
bg="#F5F7FA").pack(side="left",padx=10)

tk.Radiobutton(status_frame,text="Sick Leave",
variable=status_var,value="Sick Leave",
bg="#F5F7FA").pack(side="left",padx=10)


# ---------- BUTTONS ----------
btn_frame = tk.Frame(root,bg="#F5F7FA")
btn_frame.pack(pady=10)


create_btn = tk.Button(
    btn_frame,
    text="Create CSV",
    bg="#6366F1",
    fg="white",
    width=14,
    command=create_csv_button
)

create_btn.grid(row=0,column=0,padx=10)


mark_btn = tk.Button(
    btn_frame,
    text="Mark Attendance",
    bg="#22C55E",
    fg="white",
    width=14,
    command=handle_attendance
)

mark_btn.grid(row=0,column=1,padx=10)


# ---------- CALCULATOR FRAME ----------
calc_frame = tk.LabelFrame(
    root,
    text="Attendance Calculator",
    padx=10,
    pady=10,
    bg="#F5F7FA"
)

calc_frame.pack(padx=20,pady=10,fill="x")


tk.Label(calc_frame,text="Total Classes Planned",bg="#F5F7FA").grid(row=0,column=0)

total_class_entry = tk.Entry(calc_frame,width=10)

total_class_entry.grid(row=0,column=1,padx=10)


calc_btn = tk.Button(
    calc_frame,
    text="Show My Data",
    bg="#F59E0B",
    fg="white",
    command=show_attendance
)

calc_btn.grid(row=0,column=2,padx=10)


result_label = tk.Label(
    calc_frame,
    text="Attendance data will appear here",
    justify="left",
    bg="#F5F7FA",
    font=("Segoe UI",10)
)

result_label.grid(row=1,column=0,columnspan=3,pady=10)


root.mainloop()
