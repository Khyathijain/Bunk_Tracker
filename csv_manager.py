import csv
import os


def create_csv():

    if os.path.exists("attendance.csv"):
        return

    with open("attendance.csv", "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow(["USN", "Date", "Subject", "Status"])


def mark_attendance(usn, date, subject, status):

    if not os.path.exists("attendance.csv"):
        return False

    with open("attendance.csv", "a", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([usn, date, subject, status])

    return True