from schema import StudentCreate,StudentResponse
from repository.repository import StudentRepository
from model.student_model import Student
from repository.repository import StudentRepository


class StudentService:
    def __init__(self):
        self.studentRepository = StudentRepository()

    def save_student(self,student_payload: StudentCreate):
        model = Student(**student_payload.model_dump())
        db_response = self.studentRepository.add_student(model)
        return StudentResponse.model_validate(db_response)

    def get_all_students(self):
        student_list = self.studentRepository.get_all_students()
        response_list = []
        for student in student_list:
            response_list.append(StudentResponse.model_validate(student))
        return response_list
    def delete_student(self,student_id: int):
        return self.studentRepository.delete_student(student_id)

    def upate_student(self, student_id: int, student_payload: dict):
        student = self.connection.query(Student).filter(Student.id == student_id).first()
        for key, value in student_payload.items():
            setattr(student, key, value)
            self.connection.commit()
            self.connection.refresh(student)



