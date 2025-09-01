"""
Attendance Register

Task:
- Track attendance of students.
- Use a dictionary { "student_id": {"name": str, "present_days": list, "absent_days": list} }
- Functions to mark attendance, check history, and get reports.
- Use your head/logic to mark multiple students at once.
- Use **kwargs for flexible reporting (e.g., only_present=True).

// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Student class with mark_present() and mark_absent().
- AttendanceRegister class that manages records.
"""



    import datetime

attendance = {}

def register_student(student_id, name):
    """Register a student in the system."""
    if student_id not in attendance:
        attendance[student_id] = {
            "name": name,
            "present_days": [],
            "absent_days": []
        }
    else:
        print(f"Student {student_id} already registered.")

def mark_present(student_ids):
    """Mark multiple students as present for today."""
    today = str(datetime.date.today())
    for student_id in student_ids:
        if student_id in attendance:
            if today not in attendance[student_id]["present_days"]:
                attendance[student_id]["present_days"].append(today)
            
            if today in attendance[student_id]["absent_days"]:
                attendance[student_id]["absent_days"].remove(today)
        else:
            print(f"Student {student_id} not registered!")

def mark_absent(student_ids):
    """Mark multiple students as absent for today."""
    today = str(datetime.date.today())
    for student_id in student_ids:
        if student_id in attendance:
            if today not in attendance[student_id]["absent_days"]:
                attendance[student_id]["absent_days"].append(today)
            
            if today in attendance[student_id]["present_days"]:
                attendance[student_id]["present_days"].remove(today)
        else:
            print(f"Student {student_id} not registered!")

def get_report(**kwargs):
    """Generate attendance report with optional filters."""
    report = {}

    for student_id, record in attendance.items():
        name = record["name"]
        total_present = len(record["present_days"])
        total_absent = len(record["absent_days"])

        if kwargs.get("only_present") and total_present == 0:
            continue
        if kwargs.get("only_absent") and total_absent == 0:
            continue

        report[student_id] = {
            "name": name,
            "present_days": record["present_days"],
            "absent_days": record["absent_days"],
            "total_present": total_present,
            "total_absent": total_absent,
        }

    return report

# ---------------- Example Usage ----------------
register_student("S1", "Alice")
register_student("S2", "Bob")
register_student("S3", "Charlie")

mark_present(["S1", "S3"])
mark_absent(["S2"])

print("Full Report:", get_report())
print("Only Present:", get_report(only_present=True))
print("Only Absent:", get_report(only_absent=True))

