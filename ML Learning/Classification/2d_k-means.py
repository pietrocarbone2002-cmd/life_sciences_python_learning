# Numerical operations for arrays and math
import numpy as np
# Plotting library for visualizing clusters
import matplotlib.pyplot as plt
# Synthetic dataset generator for sample clustering data
from sklearn.datasets import make_blobs

# K-Means clustering implemented from scratch
class KMeansClustering:

    # Initialize number of clusters k; centroids are set in fit()
    def __init__(self, k = 3):
        self.k = k
        self.centroids = None

    # Compute Euclidean distance from one data point to every centroid
    @staticmethod
    def euclidean_distance(data_point, centroids):
        return np.sqrt(np.sum((centroids - data_point)**2, axis=1))

    # Fit the model: initialize centroids, then iterate assignment + update
    def fit(self, X, max_iteration = 200):
        # Randomly place k centroids within the data range (per feature)
        self.centroids = np.random.uniform(np.amin(X, axis = 0), np.amax(X, axis=0),
                                           size = (self.k, X.shape[1]))

        # Repeat assignment + update until convergence or max_iteration
        for _ in range(max_iteration):
            y = []  # cluster assignment for each data point

            # Assignment step: assign each point to its nearest centroid
            for data_point in X:
                distances = KMeansClustering.euclidean_distance(data_point, self.centroids)
                cluster_number = np.argmin(distances)
                y.append(cluster_number)

            y = np.array(y)  # convert assignments list to a NumPy array

            cluster_indices = []  # indices of points in each cluster

            # Collect indices of points assigned to each cluster i
            for i in range(self.k):
                cluster_indices.append(np.argwhere(y == i))

            cluster_centers = []  # newly computed centroid per cluster

            # Update step: move each centroid to the mean of its assigned points
            for i, indices in enumerate(cluster_indices):
                if len(indices) == 0:
                    cluster_centers.append(self.centroids[i])  # empty cluster: keep old centroid
                else:
                    cluster_centers.append(np.mean(X[indices], axis= 0)[0])  # centroid = cluster mean

            # Convergence check: stop when np.max(old - new) change < 0.001
            if np.max(self.centroids - np.array(cluster_centers)) < 0.001:
                break
            else:
                self.centroids = np.array(cluster_centers)  # apply updated centroids

        return y  # return cluster label for each data point


#Generate 100 samples in 3 features grouped around 3 centers
data = make_blobs(n_samples = 100, n_features = 2, centers = 3)
random_points =  data[0]  # [0] keeps sample matrix; ignores labels from make_blobs

#Create K-Means model with k=3 and fit it on the generated data
kmeans = KMeansClustering(k = 3)
labels = kmeans.fit(random_points)

#Plotting
plt.scatter(random_points[:,0], random_points[:, 1], c=labels)
plt.scatter(kmeans.centroids[:, 0], kmeans.centroids[:,1], c=range(len(kmeans.centroids)),
            marker="*")
plt.title("K-Means Clustering") 
plt.xlabel("X-Data") 
plt.ylabel("Y-Data")  
plt.grid()  
plt.show()