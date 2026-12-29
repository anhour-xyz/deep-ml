
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    ssr = np.sum((y_pred - y_true) ** 2)
    sst = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - (ssr/sst)
