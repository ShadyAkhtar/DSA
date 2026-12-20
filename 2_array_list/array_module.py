from array import *

# https://docs.python.org/3/library/array.html

# array type code
# 'u' -> Unicode character -> 2 bytes
# 'w' -> wide Unicode character -> 4 bytes
# 'i' -> signed integer -> 2 bytes
# 'I' -> unsigned int -> 2 bytes
# 'f' -> floating point -> 4 bytes
# 'd' -> double precision floating point -> 8 bytes
# 'b' -> signed char -> 1 byte
# 'B' -> unsigned char -> 1 byte
# 'h' -> signed short -> 2 bytes
# 'H' -> unsigned short -> 2 bytes
# 'l' -> signed long -> 4 bytes
# 'L' -> unsigned long -> 4 bytes
#  'q' -> signed long long -> 8 bytes
#  'Q' -> unsigned long long -> 8 bytes

arr = array('i', [1, 2, 3, 4, 5])

for i in range(len(arr)):
    print(arr[i], end=" ")

print("\n")

for x in arr:
    print(x, end=" , ")

print("\n")

print(arr.typecode)
arr.reverse()
for x in arr:
    print(x, end=" ")

print("\n")

arr.insert(2, 99)  # Insert 99 at index 2
for x in arr:
    print(x, end=" ")

print("\n")

arr.append(42)  # Append 42 to the end of the array
for x in arr:
    print(x, end=" ")
print("\n")

arr[3] = 100  # Update the element at index 3 to 100
for x in arr:
    print(x, end=" ")
print("\n")

copyArray = array(arr.typecode, (x*2 for x in arr))
for x in copyArray:
    print(x, end=" ")
print("\n")

# pop
arr.pop()  # Remove the last element
arr.pop(2)  # Remove the element at index 2
arr.remove(100)  # Remove the first occurrence of 100
for x in arr:
    print(x, end=" ")
print("\n")

abc = arr[1:4]  # Get a slice of the array from index 1 to 3
for x in abc:
    print(x, end=" ")
print("\n")

#  reverse using slicing
reversedArray = arr[::-1]
for x in reversedArray:
    print(x, end=" ")
print("\n")

# find element index
index_of_42 = arr.index(5)  # Find the index of the first occurrence of 42
print(index_of_42, "\n")

print(type(arr))