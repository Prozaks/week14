class bankaccount:
    def __init__(self, account_name: str, account_number: int, bank_name: str):
        self.account_name: str = account_name
        self.account_number: int = account_number
        self.bank_name: str = bank_name

    def get_account_number(self) -> int:
        return self.account_number
    
    def get_account_name(self) -> str:
        return self.account_name
    
    def get_bank_name(self):
        return self.bank_name
    
zakka_account = bankaccount("Yilkime Zakka Goter", 3079853230, "First bank")
z = zakka_account.get_account_number()
p = zakka_account.get_account_name()
l = zakka_account.get_bank_name()
print(zakka_account)
print(z)
print(p)
print(l)

