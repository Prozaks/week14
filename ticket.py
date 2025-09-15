class TicketPlatform:
    def __init__(self, location, total_tickets=100):
        self.location = location
        self.total_tickets = total_tickets
        self.remaining_tickets = total_tickets

    def purchase(self, number_of_tickets):
        if number_of_tickets <= 0:
            return f"Invalid ticket number: {number_of_tickets}"
        if number_of_tickets > self.remaining_tickets:
            return f"Not enough tickets! Only {self.remaining_tickets} left."
        
        self.remaining_tickets -= number_of_tickets
        return f"Purchased {number_of_tickets} ticket(s) for {self.location}. Remaining: {self.remaining_tickets}"

    def show_status(self):
        return f"Location: {self.location}, Total: {self.total_tickets}, Remaining: {self.remaining_tickets}"


# --- Example Usage ---
concert = TicketPlatform("Lagos Concert", 100)

print(concert.purchase(10))   # Buy 10 tickets
print(concert.purchase(5))    # Buy 5 tickets
print(concert.purchase(90))   # Try to buy more than remaining
print(concert.purchase(20))   # Buy 20 tickets
print(concert.show_status())  # Show ticket info
