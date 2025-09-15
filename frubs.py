from fruits import Array

arr = Array()

arr.append("Apple")
arr.append("Mango")
arr.append("Banana")
arr.append("Orange")
print(arr)

arr.remove("Mango")
print("After remove", arr)

arr.insert(1, "kiwi")
print(arr)

print(arr.pop(3))
print(arr)

