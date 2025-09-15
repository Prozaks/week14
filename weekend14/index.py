from array_module import Array

arr = Array()

arr.append(10)
arr.append(20)
arr.append(30)
print(arr)

arr.insert(1, 15)
print(arr)

arr.remove(20)
print(arr)

print(arr.pop(0))
print(arr)