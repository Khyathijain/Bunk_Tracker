import tkinter as tk
from tkinter import ttk, messagebox
from csv_manager import create_csv, mark_attendance

# 📌 DATASET (Subject Codes)
subjects_data = {
    "1": ["BExxxx101", "BExxxx102", "BExxxx103", "BExxxx104", "BExxxx108", "BExxxx155", "BExxxx156"],
    "2": ["BExxxx201", "BExxxx202", "BExxxx203", "BExxxx204", "BExxxx208", "BExxxx255", "BExxxx256"],
    "3": ["BExxxx301", "BExxxx302","BExxxx303", "BExxxx304", "BExxxx308", "BExxxx355", "BExxxx356"],
    "4": ["BExxxx401", "BExxxx402", "BExxxx403", "BExxxx404", "BExxxx408", "BExxxx455", "BExxxx456"],
    "5": ["BExxxx501", "BExxxx502", "BExxxx503", "BExxxx504", "BExxxx508", "BExxxx555", "BExxxx556"],
    "6": ["BExxxx601", "BExxxx602", "BExxxx603", "BExxxx604", "BExxxx608", "BExxxx655", "BExxxx656"],
    "7": ["BExxxx701", "BExxxx702", "BExxxx703", "BExxxx704", "BExxxx708", "BExxxx755", "BExxxx756"],
}

# 🔁 Update subject dropdown based on semester
def update_subjects(event):
    selected_sem = sem_combo.get()
    subject_combo['values'] = subjects_data.get(selected_sem, [])
    subject_combo.set("")  # clear previous selection
    
FILE_NAME = "attendance.csv"

def handle_attendance():
    usn = usn_entry.get()
    date = f"{day_var.get()}-{month_var.get()}-{year_var.get()}"
    subject = subject_combo.get()
    status = status_var.get()

    if usn == "":
        messagebox.showerror("Error", "Enter USN!")
        return

    if day_var.get() == "" or month_var.get() == "" or year_var.get() == "":
        messagebox.showerror("Error", "Select full date!")
        return

    if subject == "":
        messagebox.showerror("Error", "Select subject!")
        return

    success = mark_attendance(usn, date, subject, status)

    if success:
        messagebox.showinfo("Saved", f"{status} marked for {subject} on {date}")
        
def calculate():
    try:
        total = float(entry_total.get())
        attended = float(entry_attended.get())
        completed = float(entry_completed.get())
        required = float(entry_required.get())

        current = (attended / completed) * 100

        # Bunk calculation
        z = int((attended * 100 / required) - completed)
        if z < 0:
            z = 0

        # ✅ LIMIT BUNK TO REMAINING CLASSES
        remaining = total - completed
        z = min(z, remaining)

        # ---------- BUNK COLOR ----------
     
        if z == remaining and remaining > 0:
            bunk_color = "green"   # ✅ highest priority condition

        elif z == 0:
            bunk_color = "red"
        elif z <= 2:
            bunk_color = "orange"
        elif z <= 4:
            bunk_color = "yellow"
        else:
            bunk_color = "green"

        # ---------- ATTENDANCE COLOR ----------
        diff = current - required

        if diff >= 10:
            att_color = "green"
        elif diff >= 5:
            att_color = "yellow"
        else:
            att_color = "red"

        # ---------- UPDATE UI ----------
        current_label.config(
            text=f"Current Attendance: {current:.2f}%",
            bg=att_color
        )

        bunk_label.config(
            text=f"Bunk Allowed: {int(z)} hrs",
            bg=bunk_color
        )

    except:
        current_label.config(text="Invalid Input")
        bunk_label.config(text="")

# Window
root = tk.Tk()
root.title("Bunk Tracker")
root.geometry("400x500")
root.configure(bg="white")

# Title
title = tk.Label(root, text="BUNK TRACKER", bg="#6ED3CF",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)


# Dropdown Frame
frame_top = tk.Frame(root, bg="white")
frame_top.pack(pady=5)

# USN (NEW - Proper Alignment)
tk.Label(frame_top, text="USN", bg="white").grid(row=0, column=0, padx=5, pady=5)
usn_entry = tk.Entry(frame_top)
usn_entry.grid(row=0, column=1, padx=5, pady=5)

# Semester Dropdown
tk.Label(frame_top, text="Semester", bg="white").grid(row=1, column=0, padx=5, pady=5)
sem_combo = ttk.Combobox(frame_top, values=list(subjects_data.keys()))
sem_combo.grid(row=1, column=1, padx=5, pady=5)
sem_combo.bind("<<ComboboxSelected>>", update_subjects)

# Subject Dropdown
tk.Label(frame_top, text="Subject Code", bg="white").grid(row=2, column=0, padx=5, pady=5)
subject_combo = ttk.Combobox(frame_top)
subject_combo.grid(row=2, column=1, padx=5, pady=5)

# ---------------- ATTENDANCE SECTION ----------------

# Create CSV Button (TOP)
tk.Button(root, text="Create CSV", bg="#A0E7E5", command=create_csv).pack(pady=5)

# Date Input
# ---------------- DATE DROPDOWN ----------------

tk.Label(root, text="Select Date", bg="white").pack()

date_frame = tk.Frame(root, bg="white")
date_frame.pack(pady=5)

# Day
day_var = tk.StringVar()
day_combo = ttk.Combobox(date_frame, textvariable=day_var, width=5,
                         values=[f"{i:02d}" for i in range(1, 32)])
day_combo.grid(row=0, column=0, padx=5)

# Month
month_var = tk.StringVar()
month_combo = ttk.Combobox(date_frame, textvariable=month_var, width=5,
                           values=[f"{i:02d}" for i in range(1, 13)])
month_combo.grid(row=0, column=1, padx=5)

# Year
year_var = tk.StringVar()
year_combo = ttk.Combobox(date_frame, textvariable=year_var, width=7,
                          values=[str(i) for i in range(2020, 2035)])
year_combo.grid(row=0, column=2, padx=5)

# Present / Absent
status_var = tk.StringVar(value="Present")

tk.Radiobutton(root, text="Present", variable=status_var, value="Present", bg="white").pack()
tk.Radiobutton(root, text="Absent", variable=status_var, value="Absent", bg="white").pack()

# Mark Attendance Button
tk.Button(root, text="Mark Attendance", bg="#B4F8C8", command=handle_attendance).pack(pady=5)

# Inputs
frame = tk.Frame(root, bg="white")
frame.pack(pady=10)

tk.Label(frame, text="Total Classes", bg="white").grid(row=0, column=0)
entry_total = tk.Entry(frame)
entry_total.grid(row=0, column=1)

tk.Label(frame, text="Classes Attended", bg="white").grid(row=1, column=0)
entry_attended = tk.Entry(frame)
entry_attended.grid(row=1, column=1)

tk.Label(frame, text="Classes Passed", bg="white").grid(row=2, column=0)
entry_completed = tk.Entry(frame)
entry_completed.grid(row=2, column=1)

tk.Label(frame, text="Required %", bg="white").grid(row=3, column=0)
entry_required = tk.Entry(frame)
entry_required.grid(row=3, column=1)

# Button
btn = tk.Button(root, text="Calculate", bg="#6ED3CF", command=calculate)
btn.pack(pady=15)

# Output
current_label = tk.Label(root, text="Current Attendance: -", bg="#6ED3CF", width=30)
current_label.pack(pady=5)

bunk_label = tk.Label(root, text="Bunk Allowed: -", bg="#D8A7FF", width=30)
bunk_label.pack(pady=5)

root.mainloop()