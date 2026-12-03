# Assignment 3 - Exception Handling, Scenario 3: Precious Metal Loan

# All four arguments are required. Missing arguments cause TypeError.
def calculate_interest(metal, purity, amount, tenure):
    # Interest rates from the assignment answer (in percent).
    rates = {
        "gold": {18: 10.5, 22: 9.5, 24: 8.5},
        "silver": {925: 12.0, 950: 11.5, 999: 11.0},
        "platinum": {900: 10.0, 950: 9.5, 999: 9.0}
    }
    metal = metal.strip().lower()
    if metal not in rates:
        raise ValueError("Invalid metal type")

    # Accept gold purity as either 22 or '22K', for example.
    if isinstance(purity, str):
        purity = purity.strip().upper()
        if metal == "gold" and purity.endswith("K"):
            purity = purity[:-1]
        purity = int(purity)

    if purity not in rates[metal]:
        raise ValueError("Invalid purity for " + metal)
    if amount <= 0 or tenure <= 0:
        raise ValueError("Amount and tenure must be positive")

    rate = rates[metal][purity]
    interest = amount * rate * tenure / 100
    return rate, interest


# Each tuple represents one function call to test.
test_cases = [
    (),                            # Missing all arguments
    ("gold",),                     # Missing purity, amount and tenure
    ("gold", 22),                  # Missing amount and tenure
    ("gold", 22, 500000),          # Missing tenure
    ("silver",),                   # Missing multiple arguments
    ("diamond", 999, 100000, 2),   # Invalid metal
    ("gold", 15, 100000, 2),        # Invalid purity
    ("gold", 22, 500000, 2)         # Valid loan
]

for args in test_cases:
    print("\nTesting:", args)
    try:
        # *args unpacks the tuple into separate function arguments.
        rate, interest = calculate_interest(*args)
    except TypeError as e:
        print("TypeError:", e)
    except ValueError as e:
        print("ValueError:", e)
    else:
        # Runs only if there is no exception.
        print("Interest rate:", rate, "%")
        print(f"Interest: Rs. {interest:.2f}")
    finally:
        print("Loan interest check finished")
