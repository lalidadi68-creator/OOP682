from models.classroom import ClassRoom
from models.student import Student


oop = ClassRoom("oop")
oop.add_student(Student(1,"alice",20,"s001"))
oop.add_student(Student(2,"ilice",20,"s002"))
print(f"{oop.name} registered {len(oop)} student")
oop.add_student(Student(3,"charlie",21,"s003"))
print("student in the class:")
for i in range(len(oop)):
    print(oop[i])
