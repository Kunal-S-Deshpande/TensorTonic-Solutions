import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    z=np.asarray(x,dtype=float)
    return (1/(1+np.exp(-1*z))) 
    """
    if len(z)>1:
        y=[1/(1+np.exp(-1*a)) for a in z]
        return y
    else:
        return (1/(1+np.exp(-1*z)))# Write code here
    """
