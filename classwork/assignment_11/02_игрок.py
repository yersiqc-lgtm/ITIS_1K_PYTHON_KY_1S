class Player:
    def __init__(self, name, points): self.name, self.points = name, points
    def __str__(self): return f"{self.name}: {self.points} баллов"
    def __repr__(self): return f"Player(name={self.name!r}, points={self.points})"

p = Player("Аня", 7)
assert str(p) == "Аня: 7 баллов" and repr(p) == "Player(name='Аня', points=7)"
q = Player("O'Neil", 0)
assert repr(q) == f"Player(name={q.name!r}, points={q.points})"
assert isinstance(str(q), str)
