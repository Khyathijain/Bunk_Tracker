import csv


def calculate_from_csv(csv_file, required_percentage=75):

    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

    # subjects are in row 3
    subjects = rows[2][1:]

    results = {}

    for i, subject in enumerate(subjects):

        present = 0
        absent = 0
        sick = 0
        total = 0

        # read attendance rows
        for row in rows[3:]:

            if len(row) <= i + 1:
                continue

            value = row[i + 1].strip()

            # ---- PRESENT ----
            if value == "Present":
                present += 1
                total += 1

            # ---- ABSENT ----
            elif value == "Absent":
                absent += 1
                total += 1

            # ---- SICK LEAVE ----
            elif value == "Sick Leave":
                sick += 1
                # not counted in attendance %

            # ---- NO CLASS ----
            else:
                continue

        total_classes = present + absent

        # ---------- ONLY SICK LEAVE ----------
        if total_classes == 0 and sick > 0:

            percentage = 0
            bunk = 0

        else:

            # no attendance recorded
            if total_classes == 0:
                continue

            percentage = round((present / total_classes) * 100, 2)

            bunk = int((present * 100 / required_percentage) - total_classes)

            if bunk < 0:
                bunk = 0

        results[subject] = {
            "present": present,
            "absent": absent,
            "total": total_classes,
            "percentage": percentage,
            "bunkable": bunk,
            "sick": sick
        }

    return results