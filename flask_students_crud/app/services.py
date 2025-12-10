from .repository import StudentRepository

class StudentService:

    def __init__(self, repository=None):
        self.repository = repository or StudentRepository()

    def list_students(self):
        return self.repository.get_all()

    def get_student(self, student_id):
        student = self.repository.get_by_id(student_id)
        if not student:
            raise ValueError("Estudiante no encontrado.")
        return student

    def create_student(self, data):
        required = ["nombre", "correo", "edad"]
        for r in required:
            if r not in data:
                raise ValueError(f"Falta el campo obligatorio: {r}")

        if self.repository.get_by_email(data["correo"]):
            raise ValueError("Ya existe un estudiante con ese correo.")

        return self.repository.create(
            data["nombre"],
            data["correo"],
            int(data["edad"]),
            data.get("carrera")
        )

    def update_student(self, student_id, data):
        student = self.repository.get_by_id(student_id)
        if not student:
            raise ValueError("Estudiante no encontrado.")

        new_email = data.get("correo")
        if new_email and new_email != student.correo:
            if self.repository.get_by_email(new_email):
                raise ValueError("Ya existe un estudiante con ese correo.")

        return self.repository.update(
            student,
            nombre=data.get("nombre"),
            correo=new_email,
            edad=int(data["edad"]) if "edad" in data else None,
            carrera=data.get("carrera")
        )

    def delete_student(self, student_id):
        student = self.repository.get_by_id(student_id)
        if not student:
            raise ValueError("Estudiante no encontrado.")
        self.repository.delete(student)
