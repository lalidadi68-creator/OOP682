class Person:
    def __init__(self,pid,name,age):
        self.pid = pid
        self.name = name
        self.age = age
        

class Student(Person):
    def __init__(self,pid,name,age,student_id):
        super().__init__(pid,name,age)
        self.student_id = student_id
        
class Staff(Person):
    def __init__(self,pid ,name,age,staff_id):
        super().__init__(pid,name,age)
        self.staff_id = staff_id


Student = Student(681114540540,"lalida",18,"S123")
Staff = Staff(68114540651,"bob",35,"ST456")
print(f"Student: {Student.name}, Age: {Student.age} ,StudentID: {Student.student_id}")
print(f"Staff: {Staff.name}, Age: {Staff.age}, StaffId : {Staff.staff_id}")

def def_person_info(Person):
    return f"Name: {Person.name}, Age:{Person.age}"

def_person_info(Student)
def_person_info(Staff)
        