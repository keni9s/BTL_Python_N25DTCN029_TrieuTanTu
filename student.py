from book import BaseEntity

class Person:
    def __init__(self, name):
        self.name = name

class Student(BaseEntity, Person):
    def __init__(self, id, name, class_name):
        self.id = id
        Person.__init__(self, name)
        self.class_name = class_name

    def show_info(self):
        print(f"SV: {self.id} | Tên: {self.name} | Lớp: {self.class_name}")