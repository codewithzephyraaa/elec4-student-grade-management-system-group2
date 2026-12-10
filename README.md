# Student Grade Management System

## Project Overview

A beginner-friendly Flask application for recording two assessment scores per student, calculating equal-weight averages, and showing pass/fail results. It was created for the ELEC 4 Python Programming term project.

## Project Objectives

- Model students and grade-book operations with Python classes.
- Practice Python validation, calculations, dictionaries, and lists.
- Connect Flask routes and HTML forms to Python application logic.
- Display dynamic records with Jinja2 templates.

## Group Members and Responsibilities

| Member | Contribution |
| --- | --- |
| Princess Macatantan | Flask routes in `app.py` |
| Zyron Manangan | Student and grade-book logic in `models.py` |
| Jerwayne Domdom | Page templates in `templates/` and styling in `static/` |
| Junell Manzon | Automated tests in `test_app.py` |
| Edrian Baladad | Assisted with automated tests in `test_app.py` |
| Cristalyn Casillan | Project documentation in `README.md` |

## Minimum Features

- Add a student name and at least two assessment scores.
- Calculate the final average using `(Assessment 1 + Assessment 2) / 2`.
- Display every student, their average, and PASS/FAIL status. A score of 75 or higher passes.
- Reject blank names, nonnumeric scores, and scores outside the allowed range of 0 to 100.

## Features

- Dashboard with student count, passed count, failed count, and class average.
- Automatically generated student IDs.
- Student name and assessment score validation.
- Student record table with pass/fail badges.
- Delete action with a browser confirmation prompt.
- Friendly success and error messages.
- Responsive layout for desktop and mobile screens.

## Technology

- Python 3
- Flask
- HTML5, CSS3, and Jinja2
- Python dictionaries and lists for in-memory records
- Python standard-library `unittest` for tests

## Class and Method Overview

### `Student` in `models.py`

- Attributes: `student_id`, `name`, `assessment1`, and `assessment2`.
- `calculate_average()` returns `(assessment1 + assessment2) / 2`.
- `get_status()` returns `PASS` at an average of 75 or more; otherwise it returns `FAIL`.
- The constructor validates the name and both scores before a record is created.

### `GradeBook` in `models.py`

- Stores students in a dictionary keyed by their generated ID.
- `add_student()` validates and creates a student with a unique sequential ID.
- `get_all_students()` returns the records for display.
- `delete_student()` removes a record and reports whether it existed.
- `get_class_average()`, `get_passed_count()`, and `get_failed_count()` calculate dashboard statistics.

## Grade Computation

**Final Average = (Assessment 1 + Assessment 2) / 2**

Both assessments have equal weighting. The passing threshold is **75**. A score of exactly 75 passes.

## Flask Routes

| Route | Methods | Purpose |
| --- | --- | --- |
| `/` | GET | Show the dashboard, statistics, and student records. |
| `/add` | GET, POST | Show the add form and validate/save a student. |
| `/delete/<student_id>` | POST | Delete a student record or show an error if it does not exist. |

Successful changes use the Post/Redirect/Get pattern.

## Installation

Open a terminal in the `student-grade-management-system` project folder. On Windows, create and activate a virtual environment, then install Flask:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, run the environment's Python directly with `.venv\Scripts\python.exe -m pip install -r requirements.txt`.

## Run the Application

```powershell
python app.py
```

Open the local address printed in the terminal, usually `http://127.0.0.1:5000`. Debug mode is enabled for local development only; do not expose this development server to the public internet.

## How to Use

1. Select **Add student** in the sidebar or dashboard.
2. Enter the full name and both assessment scores from 0 to 100.
3. Select **Save student**. The system assigns an ID and calculates the average and status.
4. Review the dashboard statistics and student table.
5. Select the delete icon and confirm to remove a student.

## Tests

Run the automated model and Flask route tests from this folder:

```powershell
python -m unittest -v
```

The tests cover averages of 85 and 72.5, pass/fail classification, the exact 75 passing boundary, valid scores of 0 and 100, blank names, missing values, nonnumeric scores, scores below 0 or above 100, successful deletion, and deletion of a nonexistent ID.

## Known Limitations

- **Student records are stored in memory and will reset when the application restarts.**
- The app is for local classroom demonstration and does not include login or user accounts.
- The development Flask server and secret key are not configured for production deployment.

## Repository Safety

Never commit `.venv/`, `.env` files, secrets, or environment-specific credentials such as passwords, API keys, and tokens. Keep credentials out of source files and version control. The repository-level `.gitignore` excludes common local environment and secret files.

## Repository Contributors

- Princess Macatantan
- Zyron Manangan
- Jerwayne Domdom
- Junell Manzon
- Edrian Baladad
- Cristalyn Casillan