import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    result = []
    for _ in range(n):
        result.append(1.0)
    return result
    