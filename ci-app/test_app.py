from app import add


def test_add() -> None:
    assert add(1, 2) == 3


def test_add_negative() -> None:
    assert add(-1, 1) == 0


def test_add_zero() -> None:
    assert add(0, 0) == 0
