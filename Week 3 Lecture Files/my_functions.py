import numpy as np

def F2C(degF):
    """
    Converts a number from degrees F to degrees C.
    """
    degC = 5/9*(degF - 32)
    return degC

def F2K(degF):
    """Converts a number from F to K"""
    degK = F2C(degF) + 273.15
    return degK