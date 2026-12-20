import numpy as np

arr = np.array([1, 2, 3, 4.5, 5, "a"])
for x in arr:
    print(x, end=" ")
print("\n")

print(type(arr))

# with typecode
arr_int = np.array([1, 2, 3, 4, 5], int)
for x in arr_int:
    print(x, end=" ")
print("\n")

# using linespace

arr_linspace = np.linspace(10, 20, 5)  # 5 numbers from 1 to 10
for x in arr_linspace:
    print(x, end=" ")
print("\n")

# using arange (AP - arithmetic progression - a, a+d, a+2d, ...)
arr_arange = np.arange(10, 21, 2)  # numbers from 10 to 20 with step 2
for x in arr_arange:
    print(x, end=" ")
print("\n")

# logspace
arr_logspace = np.logspace(1, 3, 5)  # 5 numbers from 10^1 to 10^3
for x in arr_logspace:
    print(x, end=" ")
print("\n")


# using zeros
arr_zeros = np.zeros(5)  # array of 5 zeros
for x in arr_zeros:
    print(x, end=" ")
print("\n")

# using ones
arr_ones = np.ones(5)  # array of 5 ones
for x in arr_ones:
    print(x, end=" ")
print("\n")

# using full
arr_full = np.full(5, 7)  # array of 5 sevens
for x in arr_full:
    print(x, end=" ")
print("\n")

# using eye (identity matrix)
arr_eye = np.eye(5)  # 5x5 identity matrix
for row in arr_eye:
    for x in row:
        print(x, end=" ")
    print("\n")

# Dimensions of an array
arr_dim = np.array([[1, 2, 3], [4, 5, 6]])
print("Array:\n", arr_dim)
print("Shape:", arr_dim.shape)
print("Number of dimensions:", arr_dim.ndim)
print("\n")

# zero dimensional array
arr_zero_dim = np.array(42)
print("Array:", arr_zero_dim)
print("Shape:", arr_zero_dim.shape)
print("Number of dimensions:", arr_zero_dim.ndim)
print("\n")

# one dimensional array
arr_one_dim = np.array([1, 2, 3, 4, 5])
print("Array:", arr_one_dim)
print("Shape:", arr_one_dim.shape)
print("Number of dimensions:", arr_one_dim.ndim)
print("\n")

# two dimensional array
arr_two_dim = np.array([[1, 2, 3], [4, 5, 6]])
print("Array:\n", arr_two_dim)
print("Shape:", arr_two_dim.shape)
print("Number of dimensions:", arr_two_dim.ndim)
print("\n")

# three dimensional array
arr_three_dim = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("Array:\n", arr_three_dim)
print("Shape:", arr_three_dim.shape)
print("Number of dimensions:", arr_three_dim.ndim)
print("\n")
