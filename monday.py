
class B_account:
    def __init__(self, account_name:str, account_number:int):
        self.account_name = str(account_name)
        self.account_number = int(account_number)

    def get_account_number(self) -> int: 
        return self.account_number

lucky_account = B_account("lu", 1234)
l = lucky_account.get_account_number()

print(lucky_account)
print(l)


class TicketPlatform:
    def __init__(self, location, total_tickets):
        self.location = location
        self.total_tickets = total_tickets
        self.remaining_tickets = total_tickets

    def purchase(number_of_tickets):
        if number_of_tickets <= 0:
            return f"Invalid number of tickets {number_of_tickets}"
        if number_of_tickets > self.remaining_tickets:
            return f"Tickets not enough! Only {self.remaining_tickets} left"
        
        self.remaining_tickets -= number_of_tickets
    def show_status(self):
        return f"Location: {self.location} Total: {self.total_tickets} Remaining {self.remaining_tickets}"

# ===========Example usage===============
concert = TicketPlatform("Lagos concert", 100)

print(concert.purchase(10))
print(concert.purchase(5))
print(concert.purchase(90))
print(concert.purchase(20))
print(concert.show_status())