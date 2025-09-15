import random

class BankAccount:
    promo_prize = 2000
    all_accounts = []        # keeps track of all registered accounts
    all_transactions = []    # keeps history of all transactions

    def __init__(self, name, amount, contact, contact_type="sms", has_promo=False):
        if has_promo:
            amount += self.promo_prize
        self.account_name = name
        self.account_balance = amount
        self.account_number = random.randint(100, 900)
        self.is_frozen = False
        self.contact = contact           
        self.contact_type = contact_type 

        # Register this account in the history of accounts
        BankAccount.all_accounts.append(self)

    def send_message(self, message):
        """Simulates sending a message by SMS or email."""
        if self.contact_type == "sms":
            print(f"📱 SMS to {self.contact}: {message}")
        else:
            print(f"📧 Email to {self.contact}: {message}")

    # Freeze account
    def freeze_account(self):
        self.is_frozen = True
        return f"Account {self.account_name} has been frozen."

    # Unfreeze account
    def unfreeze_account(self):
        self.is_frozen = False
        return f"Account {self.account_name} has been unfrozen."

    def deposit(self, amount):
        if self.is_frozen:
            return f"Transaction failed. Account {self.account_name} is frozen."
        if amount > 0:
            self.account_balance += amount
            msg = f"Credited {amount}. New balance: {self.account_balance}"
            self.send_message(msg)

            # Record transaction
            BankAccount.all_transactions.append(
                f"{self.account_name} deposited {amount}. Balance: {self.account_balance}"
            )
            return msg
        else:
            return f"Invalid amount: {amount}"

    def withdraw(self, amount):
        if self.is_frozen:
            return f"Transaction failed. Account {self.account_name} is frozen."
        if self.account_balance >= amount:
            self.account_balance -= amount
            msg = f"Debited {amount}. New balance: {self.account_balance}"
            self.send_message(msg)

            # Record transaction
            BankAccount.all_transactions.append(
                f"{self.account_name} withdrew {amount}. Balance: {self.account_balance}"
            )
            return msg
        else:
            return f"Insufficient balance. Available: {self.account_balance}"

    def transfer(self, recipient, amount_to_transfer):
        if self.is_frozen:
            return f"Transaction failed. Account {self.account_name} is frozen."
        if amount_to_transfer > 0 and self.account_balance >= amount_to_transfer:
            self.account_balance -= amount_to_transfer
            recipient.account_balance += amount_to_transfer
            
            debit_msg = f"Transferred {amount_to_transfer} to {recipient.account_name}. Balance: {self.account_balance}"
            credit_msg = f"Received {amount_to_transfer} from {self.account_name}. Balance: {recipient.account_balance}"
            
            self.send_message(debit_msg)
            recipient.send_message(credit_msg)

            # Record transaction
            BankAccount.all_transactions.append(
                f"{self.account_name} transferred {amount_to_transfer} to {recipient.account_name}"
            )
            return debit_msg
        else:
            return "Transfer failed: insufficient balance or invalid amount"

    def show_details(self):
        return f"Account: {self.account_name}, Number: {self.account_number}, Balance: {self.account_balance}, Frozen: {self.is_frozen}"

    # --- Class methods for history ---
    @classmethod
    def show_all_accounts(cls):
        return [acc.show_details() for acc in cls.all_accounts]

    @classmethod
    def show_all_transactions(cls):
        return cls.all_transactions


# --- Example Usage ---
ab = BankAccount("ab", 1000, contact="08012345678", contact_type="sms", has_promo=True)
jc = BankAccount("jc", 2000, contact="jc@mail.com", contact_type="email")

print(ab.deposit(500))
print(ab.withdraw(700))
print(ab.transfer(jc, 600))

print("---- Freezing account ----")
print(ab.freeze_account())
print(ab.deposit(1000))   # should be blocked
print(ab.withdraw(200))   # should be blocked
print(ab.transfer(jc, 300)) # should be blocked

print("---- Unfreezing account ----")
print(ab.unfreeze_account())
print(ab.deposit(1000))   # now works again

print(ab.show_details())
print(jc.show_details())

print("==== All Registered Accounts ====")
print(BankAccount.show_all_accounts())

print("==== All Transactions History ====")
print(BankAccount.show_all_transactions())
