import random
from enum import Enum
import datetime
import time

class TransactionType(Enum):
    DEBIT = "Debit"
    CREDIT = "Credit"


class AccountType(Enum):
    SAVINGS = "Savings"
    CURRENT = "Current"


class Bank:
    total_banks: int = 0

    def __init__(self, bank_name: str, bank_type: str, branches: list[str] = None, isAdmin: bool = False):
        self.bank_name: str = bank_name
        self.bank_type: str = bank_type
        self.branches: list[str] = branches if branches else []
        self.isAdmin: bool = isAdmin
        self.freezed: bool = False

        Bank.total_banks += 1

    def freeze(self, account: "Account", freeze: bool = True):
        if not self.isAdmin:
            print("Access denied! Only admins can freeze/unfreeze accounts.")
            return

        account.freezed = freeze
        state = "frozen" if freeze else "unfrozen"
        
        print(f"hello! {account.account_name}, your account number: [{account.account_number}] has been {state} by {self.bank_name}.")


class Account(Bank):
    def __init__(self, bank_name: str, bank_type: str, branches: list[str], account_name: str,
                 account_type: AccountType, balance: float):
        super().__init__(bank_name, bank_type, branches)

        self.account_name: str = account_name
        self.account_type: AccountType = account_type
        self.account_number: int = random.randint(1000000000, 9999999999)
        self.balance: float = balance
        self.freezed: bool = False
        self.notifications: list[str] = []
        self.transaction_history: list[dict] = []
        self.user_email: str = account_name + "@" + bank_name + ".com"
        self.last_tx = datetime.datetime.now()

    def deposit(self, amount: float):
        if self.freezed:
            print(f"{self.account_name}, account {self.account_number} is frozen. No deposits allowed.")
            return

        if amount > 0:
            self.balance += amount
            self._record_transaction(TransactionType.CREDIT, amount)
            self._notify(f"Deposit successful: {amount}. Balance = {self.balance}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount: float):
        if self.freezed:
            print(f"{self.account_name}, account {self.account_number} is frozen. No withdrawals allowed.")
            return

        if self.balance >= amount:
            self.balance -= amount
            self._record_transaction(TransactionType.DEBIT, amount)
            self._notify(f"Withdrawal successful: {amount}. Balance = {self.balance}")
        else:
            print("Insufficient funds.")

    def transfer(self, receiver: "Account", amount: float):
        if self.freezed:
            print(f"{self.account_name}, account {self.account_number} is frozen. You can't transfer.")
            return

        if self.balance >= amount:
            self.balance -= amount
            receiver.balance += amount

            self._record_transaction(TransactionType.DEBIT, amount, f"Transfer to {receiver.account_name}")
            receiver._record_transaction(TransactionType.CREDIT, amount, f"Transfer from {self.account_name}")

            self._notify(f"Transfer successful: {amount} to {receiver.account_name}. Balance = {self.balance}")
            receiver._notify(f"You received {amount} from {self.account_name}. Balance = {receiver.balance}")
        else:
            print("Insufficient funds for transfer.")

    def get_balance(self) -> float:
        return self.balance

    def _record_transaction(self, tx_type: TransactionType, amount: float, note: str = ""):
        transaction = {
            "type": tx_type.value,
            "amount": amount,
            "balance": self.balance,
            "note": note
        }
        self.transaction_history.append(transaction)

    def message(self, transaction_status: str, mode: str = "both") -> str:
        if mode == "sms":
            return f"SMS: {transaction_status}"
        elif mode == "email":
            return f"Email: {transaction_status}"
        elif mode == "both":
            return f"SMS & Email: {transaction_status}"
        else:
            return "Invalid notification mode."

    def _notify(self, transaction_status: str):
        msg = self.message(transaction_status, mode="both")
        self.notifications.append(msg)



opay = Bank("Opay", "MFB", ["Jos"], isAdmin=True)


monie_point = Bank("Monie Point", "MFB", ["Abuja", "Lagos"], isAdmin=True)


first_bank = Bank("First Bank", "Commercial", ["Lagos", "Jos", "Imo"], isAdmin=True)

ice = Account(opay.bank_name, "MFB", ["Jos"], "iceking", AccountType.SAVINGS.value, 5000)
mike = Account("Access Bank", "Commercial", ["Lagos", "Jos"], "Mike", AccountType.CURRENT.value, 3000)

ice.deposit(3000)
ice.transfer(mike, 2000)

"""
print(ice.__dict__)
print()
print()
#print(opay.__dict__)
ice.deposit(2000)
print(ice.__dict__)
print()
print()
opay.freeze(ice, True)
print()
print()
print(ice.__dict__)
print()
print()
ice.deposit(4000)
"""

today = datetime.datetime.now()
print(today)