from flask import Blueprint, jsonify, request
from .services import StudentService

students_bp = Blueprint("students", __name__)
service = StudentService()

@students_bp.route("/students", methods=["GET"])
def list_students():
    students = service.list_students()
    return jsonify([s.to_dict() for s in students]), 200

@students_bp.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    try:
        student = service.get_student(student_id)
        return jsonify(student.to_dict()), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404

@students_bp.route("/students", methods=["POST"])
def create_student():
    data = request.get_json() or {}
    try:
        student = service.create_student(data)
        return jsonify(student.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@students_bp.route("/students/<int:student_id>", methods=["PUT", "PATCH"])
def update_student(student_id):
    data = request.get_json() or {}
    try:
        student = service.update_student(student_id, data)
        return jsonify(student.to_dict()), 200
    except ValueError as e:
        msg = str(e)
        status = 404 if "no encontrado" in msg.lower() else 400
        return jsonify({"error": msg}), status

@students_bp.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    try:
        service.delete_student(student_id)
        return jsonify({"message": "Estudiante eliminado correctamente."}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
