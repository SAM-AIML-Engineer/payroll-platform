from decimal import Decimal
from payroll import gross_pay
import pytest

def test_overtime_45_hours():
    assert gross_pay(Decimal("45"),Decimal("20")) == Decimal("950.00")

def test_no_overtime_30_hours():
    assert gross_pay(Decimal("30"), Decimal("20")) == Decimal("600")

def test_negative_hours_rejected():
    with pytest.raises(ValueError):
        gross_pay(Decimal("-1"), Decimal("20"))

def test_regular_hours():
    assert gross_pay(Decimal("40"), Decimal("20")) == Decimal("800")

def test_overtime_hours():
    assert gross_pay(Decimal("48"), Decimal("20")) == Decimal("1040")

def test_extra_overtime_hours():
    assert gross_pay(Decimal("58"), Decimal("20")) == Decimal("1440")

def test_infinite_hours_rejected():
    with pytest.raises(ValueError):
        gross_pay(Decimal("Infinity"), Decimal("20"))

def test_pay_rounded_to_cents():
    result = gross_pay(Decimal("10.25"), Decimal("33.33"))
    assert str(result) == "341.63"