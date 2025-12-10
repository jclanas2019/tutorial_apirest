import requests
from flask import Blueprint, render_template, redirect, request, url_for, flash, current_app

frontend_bp = Blueprint("frontend", __name__)

@frontend_bp.route("/")
def index():
    api = current_app.config["API_BASE_URL"]
    res = requests.get(f"{api}/students")
    students = res.json() if res.status_code == 200 else []
    return render_template("index.html", students=students)

@frontend_bp.route("/create", methods=["GET","POST"])
def create_student():
    if request.method == "POST":
        data = {
            "nombre": request.form.get("nombre"),
            "correo": request.form.get("correo"),
            "edad": request.form.get("edad"),
            "carrera": request.form.get("carrera"),
        }
        api = current_app.config["API_BASE_URL"]
        res = requests.post(f"{api}/students", json=data)
        if res.status_code == 201:
            return redirect(url_for("frontend.index"))
        else:
            flash(res.json().get("error", "Error desconocido"), "error")
    return render_template("create.html")

@frontend_bp.route("/edit/<int:student_id>", methods=["GET","POST"])
def edit_student(student_id):
    api = current_app.config["API_BASE_URL"]
    if request.method == "POST":
        data = {
            "nombre": request.form.get("nombre"),
            "correo": request.form.get("correo"),
            "edad": request.form.get("edad"),
            "carrera": request.form.get("carrera"),
        }
        res = requests.put(f"{api}/students/{student_id}", json=data)
        if res.status_code == 200:
            return redirect(url_for("frontend.index"))
        else:
            flash(res.json().get("error"), "error")

    res = requests.get(f"{api}/students/{student_id}")
    student = res.json() if res.status_code == 200 else None
    return render_template("edit.html", student=student)

@frontend_bp.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    api = current_app.config["API_BASE_URL"]
    requests.delete(f"{api}/students/{student_id}")
    return redirect(url_for("frontend.index"))
