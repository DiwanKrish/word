import numpy as np 
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
x=[5,2,13,23,12,15,6,4,9,21]
y=[34,43,57,85,59,78,47,74,81,96]
plt.scatter(x,y)
plt.xlabel("sales")
plt.ylabel("profit")
plt.show()
slope,intercept,r,p,std_err=stats.linregress(x,y)
def myfunc(x):
    return slope*x+intercept
my_model=list(map(myfunc,x))
print(slope)
print(intercept)
print(my_model)
print(std_err)
print(r)
print(p)
plt.scatter(x,y)
plt.xlabel("sales")
plt.ylabel("profit")
plt.plot(x,my_model,lw=4,c="orange")
plt.show()
