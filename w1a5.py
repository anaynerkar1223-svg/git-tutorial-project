import numpy as np
import matplotlib.pyplot as plt
 
normal_data=np.random.normal(loc=0,scale=1,size=1000)

beta_data=np.random.beta(a=2,b=5,size=1000)
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.hist(beta_data,bins=20)
plt.title("Beta Data Representation a=2,b=5")
plt.xlabel("Values")
plt.ylabel("Frequency")

plt.subplot(1,2,2)
plt.hist(normal_data,bins=20)
plt.title("Normal Data Representation mean=0, std=1")
plt.xlabel("values")
plt.ylabel("Freaquency")

plt.tight_layout()
plt.show()

