import numpy as np
import matplotlib.pyplot as plt
data=np.random.normal(loc=0,scale=1,size=1000)
mean_val=np.mean(data)
p25=np.percentile(data,25)
p75=np.percentile(data,75)
plt.figure()
plt.hist(data,bins=20,color='lightpink',edgecolor='black',label='Data')
plt.axvline(mean_val, linestyle='--', label=f'Mean = {mean_val:.2f}')
plt.axvline(p25, linestyle=':', label=f'25th Percentile = {p25:.2f}')
plt.axvline(p75, linestyle=':', label=f'75th Percentile = {p75:.2f}')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.legend()

plt.show()

