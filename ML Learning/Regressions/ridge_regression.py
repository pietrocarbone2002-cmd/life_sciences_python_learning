import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score

class RidgeRegression:

    #Constructor: sets up a fresh model.
    #alpha controls the strength of L2 regularization (higher = more shrinkage);
    #coef_ holds the learned feature weights, intercept_ the learned bias term.
    def __init__(self, alpha = 1.0):
        self.coef_ = None
        self.intercept_ = 0.0
        self.alpha = alpha

    #Trains the model on features X and targets y.
    #Solves the ridge regression closed form (Xb^T Xb + alpha*I)^-1 Xb^T y,
    #where Xb has a leading column of ones for the intercept; the intercept
    #itself is not penalized. Stores intercept_ and coef_ (learned weights).
    def fit(self, X, y):
        # Convert inputs to numpy arrays so matrix operations work
        X = np.array(X)
        y = np.array(y)

        #Prepend a column of ones so the intercept is learned as part of the linear system
        Xb = np.c_[np.ones((X.shape[0], 1)), X]

        #Build the L2 penalty matrix; zero out [0,0] so the intercept is not regularized
        penalty_dim = Xb.shape[1]
        I = np.eye(penalty_dim)
        I[0,0] = 0.0

        #Closed-form ridge solution
        A = np.linalg.inv(Xb.T @ Xb + self.alpha * I) @ Xb.T @ y

        #First entry is the intercept; the rest are the per-feature coefficients
        self.intercept_ = A[0]
        self.coef_ = A[1:]

    #Applies the trained model to new features X.
    #Returns predictions: X @ coef_ + intercept_ (must call fit first).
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