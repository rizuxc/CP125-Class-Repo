def is_valid_multiple(amount):
    return amount > 0 and amount % 10 == 0

def is_balance_sufficient(amount, balance):
    return balance >= amount

def process_withdrawal(amount, balance):
    if not is_valid_multiple(amount):
        return "Invalid Amount"

    if not is_balance_sufficient(amount, balance):
        return "Insufficient Funds"

    return balance - amount