import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import silhouette_score
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs

X, y = make_blobs(n_samples=500, centers=5, cluster_std=0.6, random_state=40)

cluster_numbers = [2, 3, 4, 5, 6, 7, 8, 9]
intertia = []
silhouette_scores = []

for k in cluster_numbers:

    kmeans = KMeans(n_clusters=k, random_state=40, n_init=10).fit(X)
    intertia.append(kmeans.inertia_)

    silhouette_avg = silhouette_score(X, kmeans.labels_)
    silhouette_scores.append(silhouette_avg)


n_centers = 5
kmeans = KMeans(n_clusters=n_centers, random_state=40, n_init=10).fit(X)

fig = plt.figure(figsize=(12, 10))
gs = fig.add_gridspec(2, 2)

# k-mean blobs on top, 1 row x 2 cols
ax_blobs = fig.add_subplot(gs[0, :])
ax_blobs.scatter(X[:, 0], X[:, 1], c=kmeans.labels_, cmap='viridis', s=15)
ax_blobs.scatter(kmeans.cluster_centers_[:, 0], kmeans.cluster_centers_[:, 1],
                 marker='x', color='red', s=100, linewidths=2, label='centroids')
ax_blobs.set_title(f'K-Mean blobs (k={n_centers})')
ax_blobs.legend()

# second row: inertia (left) + silhouette (right)
ax_inertia = fig.add_subplot(gs[1, 0])
ax_inertia.plot(cluster_numbers, intertia, marker='o')
ax_inertia.set_xlabel('k')
ax_inertia.set_ylabel('Inertia')
ax_inertia.set_title('Inertia vs. k')

ax_silhouette = fig.add_subplot(gs[1, 1])
ax_silhouette.plot(cluster_numbers, silhouette_scores, marker='o')
ax_silhouette.set_xlabel('k')
ax_silhouette.set_ylabel('Silhouette score')
ax_silhouette.set_title('Silhouette score vs. k')

plt.tight_layout()
plt.show()


