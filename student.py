from abc import ABC, abstractmethod


class BaseInfo(ABC):
    @abstractmethod
    def show_info(self):
        pass


class Person(BaseInfo):
    def __init__(self, person_id, name):
        self.id = person_id
        self.name = name


class Student(Person):

    def __init__(self, student_id, name, class_name):
        super().__init__(student_id, name)
        self.class_name = class_name

    def show_info(self):
        print(f"{self.id} | {self.name} | {self.class_name}")

    def __str__(self):
        return f"{self.id} | {self.name} | {self.class_name}"