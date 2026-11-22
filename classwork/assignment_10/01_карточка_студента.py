class Student:
    def __init__(self, name, group):
        self.name, self.group, self.grades = name, group, []
    def add_grade(self, g): self.grades.append(g)
    def average(self): return round(sum(self.grades) / len(self.grades), 2) if self.grades else 0
    def info(self): return f"{self.name} ({self.group}): {self.average()}"

s = Student("Аня", "ИТ-101")
assert s.name == "Аня" and s.grades == [] and s.average() == 0
s.add_grade(5); s.add_grade(4)
assert s.grades == [5, 4] and s.average() == 4.5 and s.info() == "Аня (ИТ-101): 4.5"
assert Student("Боря", "ИТ-102").grades == []
