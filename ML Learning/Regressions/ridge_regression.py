import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score

class RidgeRegression:

    def __init__(self, alpha = 1.0):
        self.coef_ = None
        self.intercept_ = 0.0
        self.alpha = alpha

    def fit(self, X, y):
        X = np.array(X)
        y = np.array(y)

        Xb = np.c_[np.ones((X.shape[0], 1)), X]

        penalty_dim = Xb.shape[1]
        I = np.eye(penalty_dim)
        I[0,0] = 0.0

        A = np.linalg.inv(Xb.T @ Xb + self.alpha * I) @ Xb.T @ y

        self.intercept_ = A[0]
        self.coef_ = A[1:]

    def predict(self, X):
        X = np.array(X)

        return X @ self.coef_ + self.intercept_

#Implementation from scratch--------------------------------

X, y = fetch_california_housing(return_X_y=True)

reg = RidgeRegression(alpha = 2)
reg.fit(X, y)

y_prediction = reg.predict(X)


#SciKit integrated method-----------------------------------

regsk = Ridge(alpha = 2)
regsk.fit(X, y)

y_predictionsk = regsk.predict(X)

print(f"R^2 - Ridge from scratch:   {r2_score(y, y_prediction)}")
print(f"R^2 - Ridge SK-learn:       {r2_score(y, y_predictionsk)}")