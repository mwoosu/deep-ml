import numpy as np

def stratified_train_test_split(X, y, test_size, random_seed=None):
    """
    Split data into train and test sets while maintaining class proportions.
    
    Args:
        X: Feature matrix of shape (n_samples, n_features)
        y: Label vector of shape (n_samples,)
        test_size: Proportion of data for test set (0 < test_size < 1)
        random_seed: Random seed for reproducibility
    
    Returns:
        X_train, X_test, y_train, y_test
    """
    np.random.seed(random_seed)
    
    classes = np.unique(y)
    train_indices = []
    test_indices = []
    for c in classes:
        indices = np.where(y == c)[0]
        np.random.shuffle(indices)
        n_test = int(len(indices)*test_size)
        train_indices.extend(indices[n_test:])
        test_indices.extend(indices[:n_test])

    X_train = X[train_indices]
    X_test = X[test_indices]
    y_train = y[train_indices]
    y_test = y[test_indices]

    return X_train, X_test, y_train, y_test