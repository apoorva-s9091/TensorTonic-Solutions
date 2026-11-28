import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A=np.asarray(A)
    n,m=A.shape
    out=np.empty((m,n),dtype=A.dtype)
    for j in range(m):
        out[j, :] = A[:,j]
    return out
    pass
