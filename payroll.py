from decimal import Decimal # We are importing decimal from library to use

def gross_pay(hours, rate) -> Decimal: #def is defined as function. -> Decimal is just a hint what does this function return
    if hours < 0:  # if condition the hours need not to be below 0
        raise ValueError("hours cannot be negative") # if the hours are below 0 it will raise ValueError and the execution stop at the same line.
    return hours * rate  # the return of the function in the sum of these
print(gross_pay(Decimal("40"), Decimal("20.50"))) # The values we entered is decimal

def gross_pay(hours:Decimal, rate:Decimal) -> Decimal:
    if hours < 0:
        raise ValueError("hours cannot be negative")
    return hours * rate
print(gross_pay(Decimal("40"), Decimal("20.50")))
print(gross_pay(40,20.50))
# print(gross_pay(Decimal("-5"), Decimal("20.50")))
# This is a negative scenario whathappen when the hours are negative
print(type(gross_pay(40, 20.50)))  # type of value we get as output
print(type(gross_pay(Decimal("40"), Decimal("20.50"))))


def gross_pay(hours: Decimal, rate: Decimal) -> Decimal:
    if not isinstance(hours, Decimal) or not isinstance(rate, Decimal):  # ask if the values are not decimal
        raise TypeError("hours and rate must be Decimal")  # if the values are other than decimal raise TypeError
    if hours < 0:
        raise ValueError("hours cannot be negative")
    return hours * rate
print(gross_pay(Decimal("40"), Decimal("20.50")))
#print(gross_pay(40,20.50))


# REGULAR_HOURS_LIMIT = Decimal("40")
# OVERTIME_MULTIPIER = Decimal("1.5")

# def gross_pay(hours:Decimal, rate:Decimal) ->Decimal:
#     if not isinstance(hours, Decimal) or not isinstance(rate, Decimal):
#         raise TypeError("hours and rate must be decimal")
#     if(hours < 0):
#         raise ValueError("hours cannot be negative")
#     if(rate < 0):
#             raise ValueError("rate cannot be negative")
#     regular_hours = min(hours, REGULAR_HOURS_LIMIT)
#     overtime_hours = max(hours - REGULAR_HOURS_LIMIT, Decimal("0"))

#     regular_pay = regular_hours * rate
#     overtime_pay = overtime_hours * rate * OVERTIME_MULTIPIER

#     return regular_pay + overtime_pay

# print(gross_pay(Decimal("55"), Decimal("20")))

REGULAR_HOURS_LIMIT = Decimal("40")
SECOUND_HOURS_LIMIT = Decimal("48")
OVERTIME_MULTIPLIER = Decimal ("1.50")
EXCESS_OVERTIME_MULTIPLIER = Decimal ("2.00")

def gross_pay(hours:Decimal, rate:Decimal) -> Decimal:
    if not isinstance(hours, Decimal) or not isinstance (rate, Decimal):
        raise TypeError("hours and rate need to be decimal")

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
    return regular_pay + overtime_pay + excess_overtime_pay

print(gross_pay(Decimal("60"),Decimal("20")))

