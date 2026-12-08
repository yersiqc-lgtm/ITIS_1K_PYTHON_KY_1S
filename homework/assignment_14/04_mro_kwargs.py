class Person:
    def __init__(self, name, gender, **kwargs):
        self.name = name
        self.gender = gender
        super().__init__(**kwargs)

class Smart:
    def __init__(self, iq, **kwargs):
        self.iq = iq
        super().__init__(**kwargs)

class Student(Smart, Person):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

s = Student(name="Аня",
            gender="F", iq=110)
assert s.name == "Аня"
assert s.gender == "F"
assert s.iq == 110
assert Student.__mro__ == (
    Student, Smart, Person, object
)
