import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    e=np.asarray(y_true,dtype=float)-np.asarray(y_pred,dtype=float)
    a=np.abs(e)
    loss=np.where(a<=delta,0.5*e**2,delta*(a-(0.5*delta)))
    return float(np.mean(loss))
    pass