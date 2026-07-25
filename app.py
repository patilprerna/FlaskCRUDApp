from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Student

app = Flask(__name__)
app.secret_key = "studentcrudsecretkey"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("home.html")


# ------------------ Add Student ------------------
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        student = Student(
            name=request.form["name"],
            age=request.form["age"],
            course=request.form["course"],
            email=request.form["email"]
        )

        db.session.add(student)
        db.session.commit()
        flash("🎉 Student added successfully!", "success")
        
        return redirect(url_for("students"))

    return render_template("add_student.html")


# ------------------ View Students ------------------
@app.route("/students")
def students():

    students = Student.query.all()

    total_students = Student.query.count()

    total_courses = len(set(student.course for student in students))

    if total_students > 0:
        average_age = round(
            sum(student.age for student in students) / total_students,
            1
        )
    else:
        average_age = 0

    return render_template(
        "students.html",
        students=students,
        total_students=total_students,
        total_courses=total_courses,
        average_age=average_age
    )

# ------------------ Update Student ------------------
@app.route("/update/<int:id>", methods=["GET", "POST"])
def update_student(id):

    student = Student.query.get_or_404(id)

    if request.method == "POST":

        student.name = request.form["name"]
        student.age = request.form["age"]
        student.course = request.form["course"]
        student.email = request.form["email"]

        db.session.commit()
        flash("✏️ Student updated successfully!", "warning")
        return redirect(url_for("students"))

    return render_template(
        "update_student.html",
        student=student
    )


# ------------------ Delete Student ------------------
@app.route("/delete/<int:id>")
def delete_student(id):

    student = Student.query.get_or_404(id)

    db.session.delete(student)

    db.session.commit()
    flash("🗑️ Student deleted successfully!", "danger")
    return redirect(url_for("students"))


if __name__ == "__main__":
    app.run(debug=True)