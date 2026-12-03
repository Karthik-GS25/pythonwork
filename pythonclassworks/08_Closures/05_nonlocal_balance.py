# 05 nonlocal balance
# A nested function can access variables from its enclosing scope.

#nonlocal scope
def create_account(initial_balance):
    balance=initial_balance
    def deposit(amount):
        nonlocal balance
        balance= balance+amount
        return balance
    return deposit
account=create_account(5000)

print(account(1000))
print(account(500))
