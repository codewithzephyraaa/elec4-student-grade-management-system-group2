"""Student and grade-book models for the grade management application."""


class Student:
    """Store one student's assessment scores and calculate their grade."""

    PASSING_THRESHOLD = 75

    def __init__(self, student_id, name, assessment1, assessment2):
        cleaned_name = str(name).strip() if name is not None else ""
        if not cleaned_name:
            raise ValueError("Please enter the student's full name.")

        self.assessment1 = self._validate_score(assessment1, "Assessment 1")
        self.assessment2 = self._validate_score(assessment2, "Assessment 2")
        self.student_id = student_id
        self.name = cleaned_name

    @staticmethod
    def _validate_score(value, label):
        if value is None or str(value).strip() == "":
            raise ValueError(f"{label} is required.")

        try:
            score = float(value)
        except (TypeError, ValueError):
            raise ValueError(f"{label} must be a number.") from None

        if not 0 <= score <= 100:
            raise ValueError(f"{label} must be between 0 and 100.")
        return score

    def calculate_average(self):
        """Return the equally weighted average of the two assessments."""
        return (self.assessment1 + self.assessment2) / 2

    def get_status(self):
        """Return PASS when the average meets the passing threshold."""
        if self.calculate_average() >= self.PASSING_THRESHOLD:
            return "PASS"
        return "FAIL"


class GradeBook:
    """Manage in-memory student records and class statistics."""

    def __init__(self):
        self.students = {}
        self.next_student_number = 1

    def add_student(self, name, assessment1, assessment2):
        student_id = f"STU-{self.next_student_number:03d}"
        if student_id in self.students:
            raise ValueError("That student ID already exists. Please try again.")

        student = Student(student_id, name, assessment1, assessment2)
        self.students[student_id] = student
        self.next_student_number += 1
        return student

    def get_all_students(self):
        return list(self.students.values())

    def delete_student(self, student_id):
        if student_id not in self.students:
            return False
        del self.students[student_id]
        return True

    def get_class_average(self):
        if not self.students:
            return 0
        total = sum(student.calculate_average() for student in self.students.values())
        return total / len(self.students)

    def get_passed_count(self):
        return sum(student.get_status() == "PASS" for student in self.students.values())

    def get_failed_count(self):
        return sum(student.get_status() == "FAIL" for student in self.students.values())