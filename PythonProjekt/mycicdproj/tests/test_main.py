from src.app.main import add, multiply

def test_multiplay():
    assert multiply(2, 4) == 8

def test_add():
    assert add(2, 3) == 5