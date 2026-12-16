import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    t = len(a)
    tmp = [1.0 for _ in range(t)]

    return a@tmp
