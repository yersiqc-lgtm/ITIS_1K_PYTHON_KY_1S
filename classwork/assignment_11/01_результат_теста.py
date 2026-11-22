class Score:
    def __init__(self, score=0): self.score = score
    @property
    def score(self): return self._score
    @score.setter
    def score(self, value):
        if not 0 <= value <= 100: raise ValueError("score")
        self._score = value

s = Score(40)
assert s.score == 40
s.score = 100
assert s.score == 100
try: s.score = 101
except ValueError: pass
else: raise AssertionError("нет ошибки")
assert s.score == 100 and Score().score == 0
