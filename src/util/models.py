import numpy as np

def exponential_model(x, a=1, b=1, c=0):
    y = a*np.exp(-b*(x - c))
    return y

def logarithmic_model(x, a=1, b=1):
    y = -a*np.log(x*b)
    return y

def inverse_model(x, a=1):
    y = a / x
    return y
