class Array:
    def __init__(self):

        
        self.array = []

    def append(self, item):
        self.array.append(item)

    def remove(self, item):
        if item not in self.array:
            raise ValueError(f"{item} not found")
        self.array.remove(item)

    def pop(self, index=None):
        return self.array.pop(index)
    
    def insert(self, index, item):
        self.array.insert(index, item)
    
    def __str__(self):
        return str(self.array)
        