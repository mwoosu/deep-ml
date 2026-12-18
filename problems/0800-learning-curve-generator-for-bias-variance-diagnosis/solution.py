import numpy as np

def learning_curve(X_train, y_train, X_val, y_val, train_sizes, degree, bias_threshold=0.5, variance_threshold=0.5):

    powers = np.arange(degree+1)
    train_errors = []
    val_errors = []
    for n in train_sizes:
        X = np.array(X_train[:n])
        y = np.array(y_train[:n])

        Phi_train = X**powers
        Phi_val = np.array(X_val)**powers
        w = np.linalg.pinv(Phi_train)@y
        y_train_pred = Phi_train@w
        y_val_pred = Phi_val@w

        train_mse = np.mean((y_train_pred-y)**2)
        val_mse = np.mean((y_val_pred-y_val)**2)

        train_errors.append(train_mse)
        val_errors.append(val_mse)

    if train_errors[-1] > bias_threshold:
        diagnosis = 'high_bias'

    elif val_errors[-1] - train_errors[-1] > variance_threshold:
        diagnosis = 'high_variance'
    else:
        diagnosis = 'good_fit'

    return {'train_errors': train_errors, 'val_errors': val_errors, 'diagnosis': diagnosis}
    