import numpy as np

numbers = input("Enter numbers separated by space: ")

num_array = np.array(numbers.split(), dtype=int)

sorted_array = np.sort(num_array)

print("Original array:", num_array)
print("Sorted array:", sorted_array)
