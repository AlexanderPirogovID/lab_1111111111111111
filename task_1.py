class Student:
    def ___init___(self, group, grades, name):
        self.name = name
        self.group = group
        self.grades= [int(grade) for grade in grades]
    def average_grade(self):
        if not self.grades: return 0
        return sum(self.grades)/len(self.grades)
    def is_excellent(self):
        return self.average_grade()>=4,5
    