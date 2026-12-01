"""Flask routes for the Student Grade Management System."""

from flask import Flask, flash, redirect, render_template, request, url_for

from models import GradeBook

app = Flask(__name__)
app.config["SECRET_KEY"] = "elec4-local-development-key"
gradebook = GradeBook()


@app.get("/")
def index():
    students = gradebook.get_all_students()
    return render_template(
        "index.html",
        students=students,
        total_students=len(students),
        passed_students=gradebook.get_passed_count(),
        failed_students=gradebook.get_failed_count(),
        class_average=gradebook.get_class_average(),
    )


@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form.get("name", "")
        assessment1 = request.form.get("assessment1")
        assessment2 = request.form.get("assessment2")

        try:
            student = gradebook.add_student(name, assessment1, assessment2)
        except ValueError as error:
            flash(str(error), "error")
            return render_template(
                "add_student.html",
                form_data=request.form,
            ), 400

        flash(f"{student.name} was added successfully.", "success")
        return redirect(url_for("index"))

    return render_template("add_student.html", form_data={})


@app.post("/delete/<student_id>")
def delete_student(student_id):
    if gradebook.delete_student(student_id):
        flash("Student record deleted.", "success")
    else:
        flash("That student record could not be found.", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)