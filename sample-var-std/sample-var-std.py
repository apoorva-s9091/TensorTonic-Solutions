import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    np.asarray(x,dtype=float)
    centered=x-np.mean(x)
    var=np.sum(centered**2)/(len(x)-1)
    return {
        "variance": float(var),
        "standard_deviation":float(np.sqrt(var)),
    }
    pass