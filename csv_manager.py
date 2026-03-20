import csv
import os
from tkinter import messagebox

FILE_NAME = "attendance.csv"

# CREATE CSV
def create_csv():
    if os.path.exists(FILE_NAME):
        messagebox.showwarning("Warning", "CSV already present!")
    else:
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["USN", "Date", "Subject", "Status"])
        messagebox.showinfo("Success", "CSV file created!")

create_csv()

# MARK ATTENDANCE
def mark_attendance(usn, date, subject, status):
    if not os.path.exists(FILE_NAME):
        messagebox.showerror("Error", "Create CSV first!")
        return False

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([usn, date, subject, status])

    return True