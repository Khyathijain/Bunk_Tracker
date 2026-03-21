import csv

def calculate_from_csv(csv_file, required_percentage=75):
    with open(csv_file, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

        # Subjects row
        subjects = rows[2][1:]

        # Store results
        results = {}

        for i, subject in enumerate(subjects):
            present = 0
            total = 0

            # Go through each date row
            for row in rows[3:]:
                value = row[i + 1]

                if value == "Present":
                    present += 1
                    total += 1
                elif value == "Absent":
                    total += 1

            # Skip subjects with no classes
            if total == 0:
                continue

            # Current attendance
            current_percentage = (present / total) * 100

            # Bunk calculation (your formula)
            z = int((present * 100 / required_percentage) - total)
            if z < 0:
                z = 0

            results[subject] = {
                "present": present,
                "total": total,
                "percentage": round(current_percentage, 2),
                "bunkable": z
            }

        return results


# ▶️ RUN
data = calculate_from_csv("attendance.csv")

for subject, info in data.items():
    print(f"\nSubject: {subject}")
    print(f"Attended: {info['present']}/{info['total']}")
    print(f"Attendance: {info['percentage']}%")
    print(f"Bunkable Classes: {info['bunkable']}")