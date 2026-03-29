import csv


# ---------- GET WORKING DAYS ----------
def get_working_days(file):

    with open(file, "r") as f:

        reader = csv.reader(f)

        first_row = next(reader)

        if first_row[0] == "WorkingDays":

            return int(first_row[1])

    return 0


# ---------- GET SUBJECTS FOR A DAY ----------
def get_subjects_for_day(file, weekday):

    with open(file, "r") as f:

        reader = csv.reader(f)

        next(reader)  # skip WorkingDays
        next(reader)  # skip header

        for row in reader:

            if row[0].strip() == weekday:

                subjects = []

                for sub in row[1:]:

                    if sub.strip() != "":
                        subjects.append(sub.strip())

                return subjects

    return []


# ---------- GET ALL SUBJECTS ----------
def get_all_subjects(file):

    subjects = set()

    with open(file, "r") as f:

        reader = csv.reader(f)

        next(reader)  # skip WorkingDays
        next(reader)  # skip header

        for row in reader:

            for sub in row[1:]:

                if sub.strip() != "":
                    subjects.add(sub.strip())

    return list(subjects)


# ---------- COUNT WEEKLY CLASSES ----------
def count_classes_per_week(file):

    subjects = {}

    with open(file, "r") as f:

        reader = csv.reader(f)

        next(reader)  # skip WorkingDays
        next(reader)  # skip header

        for row in reader:

            for sub in row[1:]:

                subject = sub.strip()

                if subject == "":
                    continue

                subjects[subject] = subjects.get(subject, 0) + 1

    return subjects


# ---------- ESTIMATE TOTAL CLASSES ----------
def estimate_total_classes(file):

    working_days = get_working_days(file)

    weeks = working_days // 5

    weekly_classes = count_classes_per_week(file)

    total_classes = {}

    for subject, count in weekly_classes.items():

        total_classes[subject] = count * weeks

    return total_classes