class Student:
    def __init__(self, name, groupp):
        self.name = name
        self.groupp = groupp
        self.grades = []

    def add_grade(self, g):
        self.grades.append(g)

    def __str__(self):
        return f"{self.name}, {self.groupp}"

    def __repr__(self):
        return f"Student({self.name!r}, {self.groupp!r})"
a = Student("Аня", "11-901")
b =  Student("Боря", "11-902")
a.add_grade(5)
assert a.grades == [5]
assert b.grades == []
assert str(a) == "Аня, 11-901"
assert repr(a) == ("Student('Аня', '11-901')")
