class ClassRoom:
    def __initf__(self,name):
        self.name = name
        self.student = []

    def add_student(self,student):
        self.student.append(student)

    def __len__(self):
        return len(self.student)
    
    def __getstate__(self,index):
        return self.student[index]
        