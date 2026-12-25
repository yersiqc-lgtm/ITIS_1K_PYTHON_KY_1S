class ExpenseFormatError(ValueError):
    pass

def load_expenses(path: str) -> list[int]:
    expenses = []
    with open(path, encoding="utf-8") as arch:
        for n, line in enumerate(arch, 1):
            if not line.strip():
                continue
            try:
                amount = int(line)
            except ValueError:
                raise ExpenseFormatError(f"line {n}: invalid amount") from None
            if not 1 <= amount <= 1000000:
                raise ExpenseFormatError(f"line {n}: invalid amount")
            expenses.append(amount)
    return expenses
