def safe_divide(texto):
    try:
        resulta = 10 / int(texto)
    except (ValueError, ZeroDivisionError):
        return None
    else:
        return resulta
    finally:
        print("Завершено")

assert safe_divide("2") == 5
assert safe_divide("0") is None
assert safe_divide("abc") is None
