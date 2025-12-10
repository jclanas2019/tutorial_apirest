from . import db
from .models import Student

class StudentRepository:

    def get_all(self):
        return Student.query.all()

    def get_by_id(self, student_id):
        return Student.query.get(student_id)

    def get_by_email(self, email):
        return Student.query.filter_by(correo=email).first()

    def create(self, nombre, correo, edad, carrera):
        student = Student(nombre=nombre, correo=correo, edad=edad, carrera=carrera)
        db.session.add(student)
        db.session.commit()
        return student

    def update(self, student, nombre=None, correo=None, edad=None, carrera=None):
        if nombre is not None:
            student.nombre = nombre
        if correo is not None:
            student.correo = correo
        if edad is not None:
            student.edad = edad
        if carrera is not None:
            student.carrera = carrera

        db.session.commit()
        return student

    def delete(self, student):
        db.session.delete(student)
        db.session.commit()
