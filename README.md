# Student Management System

A simple desktop application built with **Python**, **Tkinter**, and **JSON** to manage student records, calculate grades and percentages automatically, and view class performance summaries.

## Project Structure

```text
Python_Capstone/
├── main.py                # Tkinter desktop GUI application
├── student_management.py  # Core logic, calculations, JSON storage, and CLI mode
├── students.json          # JSON file where student records are saved
└── README.md              # Project documentation and run instructions
```

## Features

1. **Add Student**: Enter roll number, name, and marks (0–100) for English, Mathematics, Physics, Chemistry, and Computer Science. Automatically prevents duplicate roll numbers and calculates total marks, percentage, and grade.
2. **View All Students**: Displays all saved student records in a clean table (`Roll Number`, `Name`, `Total Marks`, `Percentage`, `Grade`) with an option to view individual subject marks.
3. **Search Student**: Look up a student by roll number and view all subject marks, total, percentage, grade, and pass/fail status.
4. **Delete Student**: Delete a student record by roll number after confirming in a popup dialog.
5. **Class Performance Summary**: Shows total students, class average percentage, students passed, students failed, class topper, and topper percentage.
6. **Exit**: Closes the application cleanly. All changes are saved automatically to `students.json`.

## Grading & Passing Rules

- **Grades**:
  - `90% and above`: `A+`
  - `80% – 89.99%`: `A`
  - `70% – 79.99%`: `B`
  - `60% – 69.99%`: `C`
  - `50% – 59.99%`: `D`
  - `Below 50%`: `F`
- **Passing Condition**: A student passes only if they score **33 or above** in every subject.

## Requirements

- Python 3.x (uses only built-in Python libraries: `tkinter`, `json`, `os`)
- No external packages or database setup required.

## How to Run on Windows (Using VS Code)

1. Open the project folder in **VS Code** (`File` -> `Open Folder...`).
2. Open `main.py` in the editor, or open the VS Code terminal (`Ctrl + ~`).
3. Run the GUI application:
   ```powershell
   python main.py
   ```
   *(Or click the **Run Python File** ▶ button at the top-right of VS Code while `main.py` is open.)*

*(Optional)* You can also still run the original command-line version with:
```powershell
python student_management.py
```
