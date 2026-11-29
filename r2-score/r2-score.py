import numpy as np

def r2_score(y_true: list, y_pred: list) -> float:
    """
    Returns the coefficient of determination as a Python float.
    """
    # Write code here
    y=np.asarray(y_true,dtype=float)
    p=np.asarray(y_pred,dtype=float)
    num=np.sum((y-p)**2)
    den=np.sum((y-y.mean())**2)
    if den==0:
        return 1.0 if num==0 else 0.0
    return float(1-(num/den))
    pass