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

arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)

employee_salary = np.array([50000, 60000, 75000, 90000, 100000])

print(employee_salary)
print(employee_salary.ndim , employee_salary.shape)
print(employee_salary.size)
print(employee_salary * (1 + 10 / 100))
greater_mask = np.greater(employee_salary, 70000)
print(employee_salary[greater_mask])
print(np.mean(employee_salary))