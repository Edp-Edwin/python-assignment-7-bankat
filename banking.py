"""
Bank Account Simulation

Task:
- Manage simple bank accounts.
- Store accounts in dictionary { "account_number": {"name": str, "balance": float} }
- Deposit, withdraw, transfer between accounts.
- Use *args for batch deposits/withdrawals.
- Use **kwargs for flexible account creation (e.g., overdraft_limit).

// NOT FOR THIS TASK
Future OOP Extension:
- BankAccount class with methods deposit(), withdraw(), transfer().
- Bank class to manage all accounts.
"""

accounts = {}

def create_account(account_number, name, **kwargs):
    """Create an account with optional features like overdraft_limit."""
    if account_number in accounts:
        return f"Account {account_number} already exists!"
    
    accounts[account_number] = {
        "name": name,
        "balance": 0.0,
        "overdraft_limit": kwargs.get("overdraft_limit", 0.0)
    }
    return f"Account created for {name} with number {account_number}."

def deposit(*args):
    """Deposit money into accounts.
       Format: (account_number, amount), (account_number, amount), ...
    """
    for account_number, amount in args:
        if account_number not in accounts:
            print(f"Account {account_number} not found!")
        else:
            accounts[account_number]["balance"] += amount
            print(f"Deposited {amount} into {accounts[account_number]['name']}'s account.")

def withdraw(*args):
    """Withdraw money if balance + overdraft is sufficient.
       Format: (account_number, amount), (account_number, amount), ...
    """
    for account_number, amount in args:
        if account_number not in accounts:
            print(f"Account {account_number} not found!")
        else:
            acc = accounts[account_number]
            if acc["balance"] + acc["overdraft_limit"] >= amount:
                acc["balance"] -= amount
                print(f"Withdrew {amount} from {acc['name']}'s account.")
            else:
                print(f"Insufficient funds for {acc['name']}.")

def transfer(from_acc, to_acc, amount):
    """Transfer money between accounts if funds are sufficient."""
    if from_acc not in accounts or to_acc not in accounts:
        return "One or both accounts not found!"
    
    sender = accounts[from_acc]
    receiver = accounts[to_acc]
    
    if sender["balance"] + sender["overdraft_limit"] >= amount:
        sender["balance"] -= amount
        receiver["balance"] += amount
        return f"Transferred {amount} from {sender['name']} to {receiver['name']}."
    else:
        return f"Insufficient funds in {sender['name']}'s account."

# ---------------- Example Usage ----------------
print(create_account("A1", "Alice", overdraft_limit=100))
print(create_account("A2", "Bob"))

deposit(("A1", 500), ("A2", 200))
withdraw(("A1", 100), ("A2", 50))
print(transfer("A1", "A2", 300))

print("Final Accounts:", accounts)

