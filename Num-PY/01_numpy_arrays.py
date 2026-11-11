import numpy as np

numbers = np.array([10, 20, 30, 40, 50])
print(numbers)
print(type(numbers))
# Python list
numbers = [10, 20, 30]
print(numbers * 2)

# NumPy array
numbers = np.array([10, 20, 30])

print(numbers * 2)


arr = np.array([10, 20, 30])
print(arr.ndim)  # 1

arr = np.array([[10, 20, 30], [40, 50, 60]])
print(arr.ndim)  # 2
