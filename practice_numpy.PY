import numpy as np
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

# newarr = arr.reshape(2, 3, 2)
# print(newarr)
# arr = np.array([[1, 2, 3], [4, 5, 6]])

# newarr = arr.T

# print(newarr)

# f=arr.flatten()
# a=np.transpose(arr)
# b=np.transpose(f)

# print(b)

# arr1 = np.array([[1, 2], [3, 4]])

# arr2 = np.array([[5, 6], [7, 8]])
# arr3=[]

# arr = np.concatenate((arr1, arr2),axis=0
#                      )
# for i in range(len(arr1)):
#      arr3=np.append(np.concatenate(arr1[i],arr2[i]))

# print(arr3)


arr=np.array([1,2,3,np.nan,4,5])
up=np.nanmean(arr)
arr[np.isnan(arr)]=up
print(arr)