class Movie:
    def __init__(self, title, duration, age):
        self.title, self.duration, self.age = title, duration, age

class Session:
    HALL_SIZE = 50
    def __init__(self, movie, time, seats=HALL_SIZE):
        self.movie, self.time, self.seats = movie, time, seats
    def buy(self, n):
        if n <= 0 or n > self.seats: return False
        self.seats -= n; return True
    def can_watch(self, age): return age >= self.movie.age

m = Movie("Космос рядом", 113, 6)
s = Session(m, "19:00", seats=3)
assert s.movie.title == "Космос рядом"
assert s.buy(2) and not s.buy(2) and s.seats == 1
assert not s.can_watch(5) and s.can_watch(12)
