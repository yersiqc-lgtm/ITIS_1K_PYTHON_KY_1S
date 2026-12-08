class CompareError(Exception):
    def __init__(self, message, value):
        super().__init__(message)
        self.value = value

def compare(a, b):
    if type(a) != int:
        raise CompareError("Нужны int", a)
    if type(b) != int:
        raise CompareError("Нужны int", b)
    return a - b

assert compare(5, 2) == 3
try:
    compare("1", 2)
except CompareError as e:
    assert e.value == "1"
    print(__import__("traceback").format_exc())
else:
    assert False
