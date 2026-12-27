# # Basic Indexing and Slicing
# # Create a 2D array of shape 5×5 with random integers between 1 and 50. Extract the following using slicing:
# import random
# import numpy as np
# arr=np.random.randint(1,50,25)
# new_arr=arr.reshape(5,5)
# print(new_arr)
# # All elements in the second row.
# print("second row: " ,new_arr[1,:])

# # All elements in the third column.
# print("third column : ", new_arr[:,2])

# # The submatrix from the top-left corner of size 3×3.
# print("submatrix from the top-left corner of size 3×3 : ",new_arr[:3,2:])

# # All elements greater than 30.

# x=np.array([i for i in np.nditer(new_arr) if i>30])
# print(x)
    

# # 2. Boolean Indexing

# # Create a 1D NumPy array with integers from 1 to 20. Use Boolean indexing to:
# import numpy as np
# arr=np.arange(1,21)
# print(arr)

# # Extract all even numbers.
# print(np.array([i for i in arr if i%2==0]))

# # Replace all multiples of 3 with −1-1−1.
# print(np.array([-1 if i%3==0 else i for i in arr]))

# # Create a new array containing only numbers greater than 10.
# print(np.array([i for i in arr if i>=10]))

# 3. Reshaping and Transposing

# # Create a 1D array of 16 elements. Perform the following operations:
# import numpy as np
# arr=np.arange(16)
# print(arr)
# # Reshape it into a 4×4 matrix.
# arr=arr.reshape(4,4)
# print(arr)
# # Transpose the reshaped matrix.
# x=np.transpose(arr)
# print(x)
# # Flatten the transposed matrix back into a 1D array.
# print(x.flatten())

# # Bonus: Verify that the flattened array matches the original 1D array.

# print(arr==x)

# 4. Broadcasting Operations

# # Create two arrays:
# import numpy as np
# # A 3×3 array with random integers.
# arr=np.random.randint(1,10,size=9).reshape(3,3)
# print(arr)
# # A 1D array with three elements.
# arr1=np.random.randint(1,10,size=3)
# print(arr1)

# # Perform addition, subtraction, and multiplication using broadcasting.
# print("add : ",arr+arr1)
# print("sub : ",arr-arr1)
# print("mul : ",arr*arr1)
# # Challenge: Explain how broadcasting works in each case.

# # 5. Matrix Operations

# # Create two 3×3 matrices and perform the following operations:
# import numpy as np
# arr1=np.random.randint(1,3,9).reshape(3,3)
# arr2=np.random.randint(1,3,9).reshape(3,3)
# print(arr1)
# print(arr2)
# # Matrix multiplication.
# # Element-wise multiplication.
# print(arr1*arr2)

# # Compute the determinant of one matrix.
# print(np.dot(arr1,arr2))

# # Find the eigenvalues and eigenvectors of one matrix.

# 6. Statistical Operations

# Create a 2D array of shape 5×4 with random floating-point numbers between 0 and 1. Perform the following:
# import numpy as np
# arr=np.random.randint(1,10,20).reshape(5,4)
# print(arr)
# # Calculate the mean, median, and standard deviation of the entire array.
# print(np.mean(arr))
# print(np.median(arr))
# print(np.std(arr))
# # Find the maximum and minimum values along each row.
# print(np.max(arr[:,:]))
# print(np.min(arr[:,:]))
# Normalize the array (scale values between 0 and 1).
# 7. Sorting and Searching

# Create a 1D array with random integers between 1 and 100. Perform the following:
# Sort the array in ascending order.
# Find the indices of the sorted elements.
# Search for a specific number using np.where and np.argmin.
# 8. Advanced Slicing with Steps

# Create a 6×6 matrix of integers from 1 to 36. Extract:
# Every alternate row.
# Every alternate column.
# Elements along the main diagonal using slicing (no diag function).
# 9. Manipulating Arrays

# Create a 4×4  array of random integers and perform the following:
# Add a new row of zeros to the array.
# Add a new column of ones to the array.
# Delete the second row and third column from the array.
# 10. Solving Linear Systems

# Solve the following system of linear equations using NumPy:
# 2x+y−z=8

# −3x−y+2z=−11

# −2x+y+2z=−3

# Use numpy.linalg.solve and verify the solution by substituting it back into the equations.
# 11. Generating Structured Data

# Use numpy.linspace to create an array of 50 evenly spaced values between 0 and 2π.
# Compute:
# The sine of each value.
# The cosine of each value.
# Create a 2D array combining the sine and cosine values as separate columns.
# 12. Random Sampling and Masking

# Generate a 10×10array of random integers between 1 and 100. Perform the following:
# Identify all values greater than 50 and replace them with −1-1−1.
# Count how many values are less than or equal to 50.
# Create a mask for all values divisible by 5 and extract these values into a 1D array.
# 13. Performance Comparison: NumPy vs Python Loops

# Create a 1000×1000 array of random integers between 1 and 10. Compute the sum of all elements:
# Using a Python loop.
# Using NumPy's sum function.
# Compare the execution time for both methods.
# 14. Manipulating Array Shapes

# Create a 3D array of shape 3×3 with random integers. Perform the following:
# Reshape it into a 1D array and then back into a 2D array of shape 9×3
# Swap the axes of the original 3D array.
# Split the reshaped 2D array into three equal parts along rows.
# 15. Fourier Transform of a Signal

# Use numpy.fft to compute the Fourier Transform of a sine wave. Perform the following:
# Generate a sine wave signal with a frequency of 5 Hz.
# Compute its Fourier Transform and plot the frequency spectrum.
# Verify the peak corresponds to the sine wave's frequency.
 




# s="abc"
# a=[]
# for i in range(len(s)):
#     for j in range(i,len(s)):
#         print(s[i:j+1])



# def string(s):
#     l=[]
#     def backtrack(ind,sub_str):
#         if ind==len(s):
#             l.append("".join(sub_str))
#             return 0
#         sub_str.append(s[ind])
#         backtrack(ind+1,sub_str)
#         sub_str.pop()
#         backtrack(ind+1,sub_str)
#     backtrack(0,[])
#     return l
# print(string("abc"))