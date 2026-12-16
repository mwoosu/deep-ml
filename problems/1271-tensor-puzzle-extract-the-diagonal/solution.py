import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    
    idx = np.arange(len(A))
    return A[idx, idx]
    
