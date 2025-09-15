"""
class force:
    def __init__(self, name, rank, riffle):
        self.name = name
        self.rank = rank
        self.riffle = riffle

    def display_info(self):
        return f"name {self.name}, rank {self.rank}, riffle {self.riffle}"

class army(force):
    def __init__(self, name, rank, riffle):
        super().__init__(name, rank, riffle)

    def police(force):
         def __init__(self, name, rank, riffle):
            super().__init__(name, rank, riffle)

    def roadsafety(force):
         def __init__(self, name, rank, riffle):
            super().__init__(name, rank, riffle)


soldier = army("John", "Captain", "AK-47")
officer = police("Mike", "Inspector", "Pistol")
marshal = roadsafety("Grace", "Marshal", "None")

print(soldier.display_info())
print(officer.display_info())
print(marshal.display_info())
"""

class Force:
    def __init__(self, name, rank, rifle):
        self.name = name
        self.rank = rank
        self.rifle = rifle

    def display_info(self):
        return f"Name: {self.name}, Rank: {self.rank}, Rifle: {self.rifle}"


class Army(Force):
    def __init__(self, name, rank, rifle):
        super().__init__(name, rank, rifle)


class Police(Force):
    def __init__(self, name, rank, rifle):
        super().__init__(name, rank, rifle)


class RoadSafety(Force):
    def __init__(self, name, rank, rifle):
        super().__init__(name, rank, rifle)


# Create personnel
soldier = Army("John", "Captain", "AK-47")
officer = Police("Mike", "Inspector", "Pistol")
marshal = RoadSafety("Grace", "Marshal", "None")

# Display their info
print(soldier.display_info())
print(officer.display_info())
print(marshal.display_info())

