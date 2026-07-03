================================================================================
          SMART STUDENT MANAGEMENT SYSTEM - EXECUTION GUIDE
================================================================================

PROJECT STRUCTURE:
├── main.py              → Menu-driven console interface
├── model.py             → OOP classes (Student class)
├── service.py           → Business logic & CRUD operations
├── data.txt             → Student data storage (auto-created on first run)
└── README.txt           → This file

================================================================================
HOW TO RUN THE PROJECT:
================================================================================

STEP 1: Open Command Prompt or Terminal
   - Windows: Press Win + R, type "cmd", press Enter
   - Mac: Open Terminal (Cmd + Space, type "Terminal")
   - Linux: Open your terminal

STEP 2: Navigate to the project directory
   Command: cd /path/to/project
   Example: cd C:\Users\YourName\Desktop\student-management

STEP 3: Run the application
   Command: python main.py
   
   OR (if you have Python 3 specifically):
   Command: python3 main.py

STEP 4: Follow the on-screen menu
   - Select option by entering the menu number (1-13)
   - Follow prompts to add, view, search, or manage student records
   - Data is automatically saved to data.txt

================================================================================
FEATURES AVAILABLE:
================================================================================

1. Add New Student       → Register a new student with validation
2. View All Students    → Display all registered students
3. Search by ID         → Find student by unique ID
4. Search by Name       → Find student by name
5. Search by Email      → Find student by email address
6. Add Marks            → Enter marks for different subjects
7. View Performance     → See individual student's grades and performance
8. Update Student       → Modify student information
9. Delete Student       → Remove student record
10. Sort Students       → Sort by name, ID, marks, or grade
11. Filter Students     → Filter by grade or marks range
12. Performance Report  → View comprehensive performance report
13. Exit                → Close the application

================================================================================
REQUIREMENTS:
================================================================================

- Python 3.6 or higher
- No external libraries (uses only core Python modules: json, re, os, datetime)

To check Python version:
   Command: python --version
   OR: python3 --version

================================================================================
DATA STORAGE:
================================================================================

- All student records are automatically saved to "data.txt" in JSON format
- The file is created automatically on the first student addition
- Data persists between application sessions
- You can delete "data.txt" to start fresh (data will be lost)

================================================================================
SAMPLE EXECUTION FLOW:
================================================================================

1. Run: python main.py
2. Select: 1 (Add New Student)
3. Enter Details:
   - Student ID: 101
   - Name: John Doe
   - Email: john@example.com
   - Phone: 9876543210
   - Age: 20
4. Select: 6 (Add Marks)
5. Enter Marks:
   - Student ID: 101
   - Subject: Math
   - Marks: 85
6. Select: 7 (View Performance) to see grades
7. Select: 12 (Performance Report) for summary
8. Select: 13 (Exit) to quit

================================================================================
ERROR HANDLING:
================================================================================

The system includes comprehensive error handling for:
- Invalid student IDs (must be positive integers)
- Invalid names (must be non-empty strings)
- Invalid emails (must be valid email format)
- Invalid phone numbers (must be 10 digits)
- Invalid ages (must be 5-100)
- Invalid marks (must be 0-100)
- Duplicate student IDs (system prevents duplicates)
- Missing students (when searching/updating/deleting)

If an error occurs, the system will display a clear error message and return
to the menu to try again.

================================================================================
TROUBLESHOOTING:
================================================================================

Q: "python: command not found" or "python is not recognized"
A: Install Python from https://www.python.org or use "python3" instead

Q: "ModuleNotFoundError: No module named 'service'"
A: Make sure all files (main.py, model.py, service.py) are in the same folder

Q: Data not saving
A: Check if the folder has write permissions. Run from a folder you can write to.

Q: Can't run main.py
A: Try: python3 main.py (instead of python main.py)

================================================================================
ADVANCED ENHANCEMENTS INCLUDED:
================================================================================

✓ Automatic grade calculation (A+, A, B, C, D, F based on marks)
✓ Multiple subject support per student
✓ Sorting functionality (by name, ID, marks, grade)
✓ Filtering functionality (by grade, marks range)
✓ Comprehensive performance reports
✓ Data persistence (JSON-based)
✓ Input validation for all fields
✓ Exception handling for all operations
✓ Duplicate prevention
✓ Search functionality (multiple methods)
✓ Update and delete operations

================================================================================
