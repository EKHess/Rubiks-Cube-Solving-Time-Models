'''
We want to pass in the x and y data, and a model function, and return the x and y data the model predicts, and a tuple of the fit parameters
'''
from scipy.optimize import curve_fit
import numpy as np
from .models import exponential_model

def model_exp_data(x, y, guess):
    # Curve fit the data
    popt, ___ = curve_fit(exponential_model, x, y, p0=guess)

    # Using the output fitting params, generate model x and y values
    x_min, x_max = np.min(x), np.max(x)
    x_model = np.arange(x_min, x_max, 0.1)

    a, b, c = popt[0], popt[1], popt[2]
    y_model = exponential_model(x_model, a, b, c)

    return x_model, y_model, popt

