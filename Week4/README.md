# Attendance Summary

## Description

`attendance_summary.py` reads `attendance.csv`, summarizes attendance for each student, calculates each student's attendance percentage, and assigns `Good` or `Low Attendance` classification.

## Input Format

The CSV may use either of these header styles:

| Required field | Supported names |
|---|---|
| Student ID | `Student ID`, `student_id` |
| Name | `Name`, `name` |
| Status | `Status`, `status` |

Headers are normalized automatically before validation.

## Attendance Rules

- `Present` counts toward present classes.
- `Absent`, `Late`, and `Excused` count toward absent/non-present classes.
- Status values are case-insensitive.
- Unknown status values raise a `ValueError` with the relevant CSV row number.

## Attendance Calculation

For each student:

$$
\text{attendance percentage} = \frac{\text{present classes}}{\text{total classes}} \times 100
$$

- 75% or higher: `Good`
- Below 75%: `Low Attendance`
- No records: `0.0%`

## Output Structure

The `summarize_attendance(csv_file)` function returns a dictionary keyed by student ID. Each entry contains:

- `name`
- `total_classes`
- `present_classes`
- `absent_classes`
- `attendance_percentage`
- `classification`

## Usage

Run the script from this directory:

```powershell
python .\attendance_summary.py
```

The script prints the complete attendance summary dictionary.

## Verification

The implementation was tested against `attendance.csv` and completed successfully with exit code 0.

## Word Deliverable

- [Copilot critique](Copilot_Critique.docx)
