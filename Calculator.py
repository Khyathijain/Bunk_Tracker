import csv
import os
import math
from timetable import estimate_total_classes


def calculate_from_csv(attendance_file, timetable_file):

    if not os.path.exists(attendance_file):
        return {}

    subject_data = {}

    with open(attendance_file, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)

        print("HEADERS:", reader.fieldnames)  # debug

        for row in reader:

        
            subject = row.get("Subject", "").strip()
            status = row.get("Status", "").strip()

            if subject not in subject_data:
                subject_data[subject] = {
                    "present": 0,
                    "absent": 0,
                    "sick": 0
                }

            if status == "Present":
                subject_data[subject]["present"] += 1

            elif status == "Absent":
                subject_data[subject]["absent"] += 1

            elif status == "Sick Leave":
                subject_data[subject]["sick"] += 1

    planned_classes = estimate_total_classes(timetable_file)

    results = {}

    threshold = 0.85

    for subject, data in subject_data.items():

        present = data["present"]
        absent = data["absent"]
        sick = data["sick"]

        total = present + absent

        if total == 0:
            percentage = 0
        else:
            percentage = round((present / total) * 100, 2)

        planned_total = planned_classes.get(subject, 0)

        required_attendance = math.ceil(threshold * planned_total)

        max_bunk_total = planned_total - required_attendance

        bunked_so_far = absent

        bunkable_now = max_bunk_total - bunked_so_far

        if bunkable_now < 0:
            bunkable_now = 0

        results[subject] = {

            "present": present,
            "absent": absent,
            "sick": sick,

            "total": total,

            "attendance_hours": present,

            "percentage": percentage,

            "bunkable_now": bunkable_now,

            "planned_total": planned_total
        }

    return results