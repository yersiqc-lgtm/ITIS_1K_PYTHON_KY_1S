class Member:
    def __init__(self, member_id, name): self.member_id, self.name = member_id, name
    def __eq__(self, other):
        if not isinstance(other, Member): return NotImplemented
        return self.member_id == other.member_id

a, b, c = Member("M1", "Аня"), Member("M1", "Анна"), Member("M2", "Аня")
assert a == b and a is not b and a != c
assert (a == "M1") is False and a.__eq__("M1") is NotImplemented
