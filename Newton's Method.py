# -*- coding: utf-8 -*-
"""
Created on Tue Sep  9 12:03:47 2025

@author: zacha
"""
import numpy as np 
import math

X=[]

def f(x):
    return x**2+2*x-1/4
def fprime(x):
    # %%
    return 2*x+2    # %%
for x in range(-10**5,10**5+1):
    try:
        x0=x
            
        while abs(f(x0))>10**-9:
            try:
                x0=x0-f(x0)/fprime(x0)
            except:
                    
                x0+=1
                pass
        X.append(round(x0,6))
    except:
        x=x0+1
X=set(X)
print(X)            
