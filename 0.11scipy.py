#scipy mean percentile 
import numpy as np
from scipy import stats

data = [2,3,4,8,7,9,10,6,5,1]
mean = stats.tmean(data)
percentile_50 = np.percentile(data, 50)
mode = stats.mode(data)
print("Mean:", mean)
print("50th Percentile:", percentile_50)  
print("mode",stats.mode(data)) 