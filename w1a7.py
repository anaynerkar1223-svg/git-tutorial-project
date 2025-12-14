import numpy as np
arr=np.array([[1,2,3,4,5,6],[7,8,9,10,11,12],[13,14,15,16,17,18]])
oarr=np.array([0,0,2,4,5,3])
for i in range (3):
    arr[i,:]=arr[i,:]+oarr
reshaped=arr.reshape((9,2))
transposed=reshaped.T
m=np.mean(transposed)
indices=np.where(transposed>m)
print("The indices at which numbers are greater than mean are:",indices)