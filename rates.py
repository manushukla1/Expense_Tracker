
def get_rates (currency):
    """Return what 1 rupess is in that currency"""
    rates = {"USD" : 0.12, "EUR" : 0.01}
    if currency not in rates:
        raise ValueError("Unknown currency:", currency)
    return rates[currency]
def convert (amount, currency= "USD"):
    return amount * get_rates(currency)