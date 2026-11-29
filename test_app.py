
from app import get_balance

def test_get_balance():
    assert get_balance() == 1500
