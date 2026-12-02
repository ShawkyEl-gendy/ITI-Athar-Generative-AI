"""Summarize student attendance records stored in a CSV file."""

import csv


def calculate_attendance_percentage(present_classes, total_classes):
    """Return attendance as a percentage, or 0 when there are no classes."""
    if total_classes == 0:
        return 0.0
    return present_classes / total_classes * 100


def classify_attendance(attendance_percentage):
    """Classify attendance as Good or Low Attendance."""
    if attendance_percentage >= 75:
        return "Good"
    return "Low Attendance"


def summarize_attendance(csv_file):
    """Read a CSV and return attendance totals for each student ID.

    The CSV must have student_id, name, and status columns. Invalid statuses
    raise ValueError with the CSV row number.
    """
    students = {}
    required_columns = {"student_id", "name", "status"}

    with open(csv_file, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        header_aliases = {
            "student id": "student_id",
            "student_id": "student_id",
            "name": "name",
            "status": "status",
        }
        if reader.fieldnames is not None:
            reader.fieldnames = [
                header_aliases.get(field.strip().lower(), field.strip())
                for field in reader.fieldnames
            ]

        if reader.fieldnames is None or not required_columns.issubset(
            reader.fieldnames
        ):
            raise ValueError(
                "CSV must contain student_id, name, and status columns."
            )

        for row_number, row in enumerate(reader, start=2):
            student_id = (row.get("student_id") or "").strip()
            name = (row.get("name") or "").strip()
            status = (row.get("status") or "").strip().lower()

            if status not in {"present", "absent", "late", "excused"}:
                raise ValueError(
                    f"Invalid attendance status on row {row_number}: "
                    f"{row.get('status')!r}. Expected Present, Absent, Late, or Excused."
                )

            if student_id not in students:
                students[student_id] = {
                    "name": name,
                    "total_classes": 0,
                    "present_classes": 0,
                    "absent_classes": 0,
                }

            student = students[student_id]
            student["total_classes"] += 1
            if status == "present":
                student["present_classes"] += 1
            else:
                student["absent_classes"] += 1

    for student in students.values():
        percentage = calculate_attendance_percentage(
            student["present_classes"], student["total_classes"]
        )
        student["attendance_percentage"] = percentage
        student["classification"] = classify_attendance(percentage)

    return students

if __name__ == "__main__":
    print(summarize_attendance("attendance.csv"))