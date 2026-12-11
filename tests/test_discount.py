import pytest

from app.discount import final_price


def test_small_amount():
    assert final_price(1000) == 1000


def test_before_border():
    assert final_price(4999) == 4999


def test_border():
    assert final_price(5000) == 4750


def test_zero():
    with pytest.raises(ValueError):
        final_price(0)


def test_negative():
    with pytest.raises(ValueError):
        final_price(-1)
