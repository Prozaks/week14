import random

class BankAccount:
    def __init__(self, bank_name: str, bank_type: str, bank_frozen: str, bank_unfrozen: str, bank_branch: str):
        self.bank_name = bank_name
        self.bank_type = bank_type
        self.bank_branch = bank_branch
        self.transaction:list[str] = []
        self.total_customer = 0
        self.all_customer = 0
        self.all_transaction:list[str] = []

first_bank = BankAccount("first bank", "commercial", "froze", "unfrozen", "jos")
print(dir(first_bank))

class Account(BankAccount):
     def __init__(self, bank_name, bank_type, bank_frozen, bank_unfrozen, balance, bank_branch = "Abuja"):
        super().__init__(bank_name, bank_type, bank_branch)
        self.bank_name = bank_name
        self.bank_type = bank_type
        self.bank_frozen = bank_frozen
        self.bank_unfrozen = bank_unfrozen
        self.balance = balance
        self.bank_branch = bank_branch
        self.account_number = random.randint(1000000000, 9000000000)
        self.transactions_count = 0
        self.transaction = []

def send_message(self, message):
    """Simulates sending a message by SMS or email."""
    if self.contact_type == "sms":
        print(f"SMS to {self.contact}: {message}")
    else:
        print(f"Email to {self.contact}: {message}")
# Freeze account
def freeze_account(self):
    self.is_frozen = True
    return f"Account {self.account_name} has been frozen."
# Unfreeze account
def unfreeze_account(self):
    self.is_frozen = False
    return f"Account {self.account_name} has been unfrozen."

Mp = Account(first_bank.bank_name, first_bank.bank_type, first_bank.bank_frozen, first_bank.bank_unfrozen, first_bank.bank_branch, 100)
print(dir(Mp))
print(Mp.bank_name)
print(Mp.account_number)
print(Mp.balance)
print(Mp.bank_type)
print(Mp.bank_frozen)
print(Mp.bank_unfrozen)
         

