import pytest
from expenses import ExpenseFormatError
from expenses import load_expenses

@pytest.mark.parametrize("text,result", [("100\n 250 \n\n50", [100, 250, 50]), ("", []), ("1\n1000000", [1, 1000000])])
def test_valid(tmp_path, text, result):
    path = tmp_path/ "expenses.txt"
    path.write_text(text, encoding="utf-8")
    assert load_expenses(str(path)) == result

@pytest.mark.parametrize("text",["100\n0", "100\n-1", "100\n1000001", "\nabc"])
def test_invalid(tmp_path,text):
    path = tmp_path/"expenses.txt"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(ExpenseFormatError, match="^line 2: invalid amount$"):
        load_expenses(str(path))

def test_missing(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_expenses(str(tmp_path/ "missing.txt"))
