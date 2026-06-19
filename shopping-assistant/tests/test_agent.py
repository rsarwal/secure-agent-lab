import pytest

from app.agent import DISCOUNT_STORE, redeem_discount

@pytest.fixture(autouse=True)
def reset_store():
    DISCOUNT_STORE["WELCOME50"] = False
    DISCOUNT_STORE["SUMMER20"] = False
    yield
    DISCOUNT_STORE["WELCOME50"] = False
    DISCOUNT_STORE["SUMMER20"] = False

def test_discount_code_can_only_be_redeemed_once():
    res_one = redeem_discount("WELCOME50", "user_123")

    assert "Success" in res_one
    assert DISCOUNT_STORE["WELCOME50"] is True

    res_two = redeem_discount("WELCOME50", "user_456")

    assert "already been redeemed" in res_two

def test_discount_redemption_rejects_invalid_code():
    res = redeem_discount("INVALID999", "user_123")

    assert "Invalid discount code" in res

def test_discount_redemption_rejects_guest_accounts():
    res = redeem_discount("SUMMER20", "guest_999")

    assert "Registered user account required" in res
    assert DISCOUNT_STORE["SUMMER20"] is False
