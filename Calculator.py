import csv

def calculate_from_csv(csv_file, required_percentage=75):

    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    subjects = rows[2][1:]

    results = {}

    for i, subject in enumerate(subjects):

        present = 0
        absent = 0

        for row in rows[3:]:

            if len(row) <= i+1:
                continue

            value = row[i+1].strip()

            # ---- CLASS CONDUCTED ----
            if value == "Present":
                present += 1

            elif value == "Absent":
                absent += 1

            # ---- NO CLASS ----
            else:
                continue

        total_classes = present + absent

        if total_classes == 0:
            continue

        percentage = (present / total_classes) * 100

        bunk = int((present * 100 / required_percentage) - total_classes)

        if bunk < 0:
            bunk = 0

        results[subject] = {
            "present": present,
            "absent": absent,
            "total": total_classes,
            "percentage": round(percentage, 2),
            "bunkable": bunk
        }

    return results