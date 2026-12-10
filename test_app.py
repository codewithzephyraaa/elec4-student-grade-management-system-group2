"""Automated tests for the student model and Flask routes."""

import unittest

import app as grade_app
from models import GradeBook, Student


class StudentTests(unittest.TestCase):
    def test_equal_weight_average_and_pass(self):
        student = Student("STU-001", "Alex Santos", 80, 90)
        self.assertEqual(student.calculate_average(), 85)
        self.assertEqual(student.get_status(), "PASS")

    def test_fractional_average_and_fail(self):
        student = Student("STU-002", "Jamie Cruz", 70, 75)
        self.assertEqual(student.calculate_average(), 72.5)
        self.assertEqual(student.get_status(), "FAIL")

    def test_passing_boundary_and_score_boundaries(self):
        self.assertEqual(Student("STU-003", "Pat Lee", 75, 75).get_status(), "PASS")
        self.assertEqual(Student("STU-004", "Sam Tan", 0, 0).calculate_average(), 0)
        self.assertEqual(Student("STU-005", "Kai Lim", 100, 100).calculate_average(), 100)

    def test_rejects_invalid_student_data(self):
        invalid_students = [
            ("   ", 80, 90, "full name"),
            ("Alex", "", 90, "required"),
            ("Alex", "abc", 90, "number"),
            ("Alex", -5, 90, "between 0 and 100"),
            ("Alex", 105, 90, "between 0 and 100"),
        ]
        for name, first_score, second_score, message in invalid_students:
            with self.subTest(name=name, score=first_score):
                with self.assertRaisesRegex(ValueError, message):
                    GradeBook().add_student(name, first_score, second_score)


class FlaskRouteTests(unittest.TestCase):
    def setUp(self):
        self.original_gradebook = grade_app.gradebook
        grade_app.gradebook = GradeBook()
        grade_app.app.config.update(TESTING=True)
        self.client = grade_app.app.test_client()

    def tearDown(self):
        grade_app.gradebook = self.original_gradebook

    def test_dashboard_shows_empty_state(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"No students yet", response.data)

    def test_add_student_redirects_and_updates_dashboard(self):
        response = self.client.post(
            "/add",
            data={"name": "Alex Santos", "assessment1": "80", "assessment2": "90"},
        )
        self.assertEqual(response.status_code, 302)
        dashboard = self.client.get(response.headers["Location"])
        self.assertIn(b"STU-001", dashboard.data)
        self.assertIn(b"85.0%", dashboard.data)
        self.assertIn(b"PASS", dashboard.data)

    def test_add_route_rejects_missing_and_invalid_values(self):
        invalid_forms = [
            ({"name": "   ", "assessment1": "80", "assessment2": "90"}, b"full name"),
            ({"name": "Alex", "assessment1": "abc", "assessment2": "90"}, b"number"),
            ({"name": "Alex", "assessment1": "105", "assessment2": "90"}, b"between 0 and 100"),
            ({"name": "Alex", "assessment1": "-5", "assessment2": "90"}, b"between 0 and 100"),
            ({"name": "Alex", "assessment1": "80"}, b"Assessment 2 is required"),
        ]
        for form_data, message in invalid_forms:
            with self.subTest(form_data=form_data):
                response = self.client.post("/add", data=form_data)
                self.assertEqual(response.status_code, 400)
                self.assertIn(message, response.data)
                self.assertEqual(grade_app.gradebook.get_all_students(), [])

    def test_delete_existing_and_missing_student(self):
        student = grade_app.gradebook.add_student("Alex Santos", 80, 90)
        response = self.client.post(f"/delete/{student.student_id}")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(grade_app.gradebook.get_all_students(), [])

        response = self.client.post("/delete/STU-999")
        dashboard = self.client.get(response.headers["Location"])
        self.assertIn(b"could not be found", dashboard.data)


if __name__ == "__main__":
    unittest.main()