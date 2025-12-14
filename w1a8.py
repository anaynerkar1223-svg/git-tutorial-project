import numpy as np
arr=np.random.poisson(lam=5,size=20)
m=np.mean(arr)
s=np.std(arr)
narr=(arr-m)/s
print("The normalised array is:",narr)