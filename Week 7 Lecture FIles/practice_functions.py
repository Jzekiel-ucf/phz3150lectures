import numpy as np

def add_two(number, printit = None):
    """ fahhhh"""
    newnumber = number + 2
    if printit is not None:
        print(f"The sum of {number} + 2 = {newnumber}!!")
    return newnumber

def txt2array(filename):
    data = np.genfromtxt(filename)
    return data

def array2txt(data,filename):
    np.savetxt(data(fmt = "%.2f",filename)
    print(f"Data saved to {filename} !")
    