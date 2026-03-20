total_hours = int(input("Enter total hours: "))
required_percentage = int(input("Enter required attendance %: "))
a = int(input("Enter hours completed: "))
b = int(input("Enter hours attended: "))

# Current attendance
current_percentage = (b / a) * 100

# Correct max bunk calculation
z = int((b * 100 / required_percentage) - a)

if z < 0:
    z = 0

# Final attendance after bunking z classes
final_attended = b
final_total = a + z
final_percentage = (final_attended / final_total) * 100

print(f"Current Attendance: {current_percentage:.2f}%")
print("Classes you can bunk:", z)
