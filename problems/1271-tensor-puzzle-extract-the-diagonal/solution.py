import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    
    return [col for i, row in enumerate(A) for j, col in enumerate(row) if i == j]
    
