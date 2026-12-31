from decimal import Decimal, ROUND_HALF_UP

REGULAR_HOURS_LIMIT = Decimal("40")
SECOUND_HOURS_LIMIT = Decimal("48")
OVERTIME_MULTIPLIER = Decimal ("1.50")
EXCESS_OVERTIME_MULTIPLIER = Decimal ("2.00")

def gross_pay(hours:Decimal, rate:Decimal) -> Decimal:
    if not isinstance(hours, Decimal) or not isinstance (rate, Decimal):
        raise TypeError("hours and rate need to be decimal")

    if not hours.is_finite() or not rate.is_finite():
        raise ValueError("hours and rate must be finite numbers")

    if hours < 0 :
        raise ValueError("hours cannot be negative")

    if rate < 0 :
            raise ValueError("rate cannot be negative")

    regular_hours = min (hours, REGULAR_HOURS_LIMIT)
    overtimehours = max(min(hours, SECOUND_HOURS_LIMIT) - REGULAR_HOURS_LIMIT, Decimal("0"))
    excess_overtimehours = max(hours - SECOUND_HOURS_LIMIT, Decimal("0"))

    regular_pay = regular_hours * rate
    overtime_pay = overtimehours * rate * OVERTIME_MULTIPLIER
    excess_overtime_pay = excess_overtimehours * rate * EXCESS_OVERTIME_MULTIPLIER
    total_pay = regular_pay + overtime_pay + excess_overtime_pay
    return total_pay.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
