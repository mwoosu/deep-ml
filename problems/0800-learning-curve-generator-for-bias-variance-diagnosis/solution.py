import numpy as np

def learning_curve(X_train, y_train, X_val, y_val, train_sizes, degree, bias_threshold=0.5, variance_threshold=0.5):
    """
    Generate a learning curve and diagnose bias vs variance.

    Returns a dict with 'train_errors', 'val_errors', and 'diagnosis'.
    """

    # y = 1 + w1x + w2x^2 ...

    X = np.array(X_train)
    powers = np.arange(degree + 1)
    train_errors = []
    val_errors = []

    Phi_train = X_train**powers
    Phi_val =  X_val**powers
    for n in train_sizes:
        Phi = Phi_train[:n]
        y = y_train[:n]
        w = np.linalg.pinv(Phi)@y

        y_train_pred = Phi @ w  
        y_val_pred = Phi_val @ w 
        train_mse = np.mean((y_train_pred-y)**2)
        val_mse = np.mean((y_val_pred-y_val)**2)

        train_errors.append(float(train_mse))
        val_errors.append(float(val_mse))


    if train_errors[-1] > bias_threshold:
        diagnosis = 'high_bias'
    elif (val_errors[-1]-train_errors[-1]) > variance_threshold:
        diagnosis = 'high_variance'
    else:
        diagnosis = 'good_fit'
    
    
    return {
    'train_errors': train_errors,
    'val_errors': val_errors,
    'diagnosis': diagnosis
    }

