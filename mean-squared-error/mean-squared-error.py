import numpy as np

def mean_squared_error(y_pred: list, y_true: list) -> float:
    """
    Returns the error as a float.
    """
    # Write code here
    predictions=np.asarray(y_pred,dtype=float)
    target=np.asarray(y_true,dtype=float)
    return float(np.mean((predictions-target)**2))
    pass