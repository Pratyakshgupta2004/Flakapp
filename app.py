from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# Database Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///employee.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# =========================
# Database Model
# =========================
class Employee(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    email = db.Column(db.String(500), nullable=False)

    def __repr__(self):
        return f"{self.sno} - {self.name}"


# Create Database Tables
with app.app_context():
    db.create_all()


# =========================
# Routes
# =========================

# Home Route
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")

        if name and email:
            employee = Employee(name=name, email=email)
            db.session.add(employee)
            db.session.commit()

        return redirect("/")

    allemployees = Employee.query.all()
    return render_template("index.html", employees=allemployees)


# About Page
@app.route("/about")
def about():
    return render_template("about.html")


# Course List Page
@app.route("/list")
def course_list():
    courses = ["python", "java", "php", "html"]
    return render_template("list.html", all=courses)


# Delete Employee
@app.route("/delete/<int:sno>")
def delete(sno):
    employee = Employee.query.filter_by(sno=sno).first()

    if employee:
        db.session.delete(employee)
        db.session.commit()

    return redirect("/")


# =========================
# Run Server
# =========================
if __name__ == "__main__":
    app.run(debug=True)
