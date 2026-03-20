import csv
import os

FILE_NAME = "attendance.csv"

subjects_data = {
    "1": ["BExxxx101", "BExxxx102", "BExxxx103", "BExxxx104", "BExxxx108", "BExxxx155", "BExxxx156"],
    "2": ["BExxxx201", "BExxxx202", "BExxxx203", "BExxxx204", "BExxxx208", "BExxxx255", "BExxxx256"],
    "3": ["BExxxx301", "BExxxx302", "BExxxx303", "BExxxx304", "BExxxx308", "BExxxx355", "BExxxx356"],
    "4": ["BExxxx401", "BExxxx402", "BExxxx403", "BExxxx404", "BExxxx408", "BExxxx455", "BExxxx456"],
    "5": ["BExxxx501", "BExxxx502", "BExxxx503", "BExxxx504", "BExxxx508", "BExxxx555", "BExxxx556"],
    "6": ["BExxxx601", "BExxxx602", "BExxxx603", "BExxxx604", "BExxxx608", "BExxxx655", "BExxxx656"],
    "7": ["BExxxx701", "BExxxx702", "BExxxx703", "BExxxx704", "BExxxx708", "BExxxx755", "BExxxx756"],
}

def create_csv(usn, sem):

    usn = usn.upper()

    subjects = subjects_data.get(sem, [])

    with open(FILE_NAME, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["", "", "USN :", usn])
        writer.writerow(["", "", "Attendance"])
        writer.writerow(["Date"] + subjects)


def mark_attendance(usn, date, subject, status):

    if not os.path.exists(FILE_NAME):
        return False

    rows = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    header = rows[2]

    if subject not in header:
        return False

    col = header.index(subject)

    date_found = False

    for i in range(3, len(rows)):

        if rows[i][0] == date:

            while len(rows[i]) < len(header):
                rows[i].append("")

            rows[i][col] = status
            date_found = True
            break

    if not date_found:

        new_row = [""] * len(header)
        new_row[0] = date
        new_row[col] = status
        rows.append(new_row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    return True