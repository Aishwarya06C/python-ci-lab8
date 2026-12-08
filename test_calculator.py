from calculator import add, subtract

def test_add():
    assert add(2, 3) == 8

def test_subtract():
    assert subtract(5, 2) == 3