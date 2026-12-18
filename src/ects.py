"""ects z 1nn i mpl"""

import numpy as np
from aeon.transformations.collection import Normalizer
from scipy.spatial.distance import cdist


def _normalize(x):
    return Normalizer().fit_transform(x)[:, 0, :]


def _leaf_mpls(neighbors, timestamps):
    full_neighbors = neighbors[-1]
    mpl = np.full(len(full_neighbors), timestamps[0], dtype=np.int64)
    for prefix_neighbors, next_length in zip(neighbors[:-1], timestamps[1:]):
        changed = prefix_neighbors != full_neighbors
        #zmiana sasiada zmienia rnn starego i nowego
        mpl[prefix_neighbors[changed]] = next_length
        mpl[full_neighbors[changed]] = next_length

    rnn_counts =np.bincount(full_neighbors, minlength=len(mpl))
    mpl[rnn_counts==0] =timestamps[-1]
    return mpl


def _pure_clusters(distances, y):
    members = {i: np.array([i]) for i in range(len(y))}

    while len(members)>1:
        nearest = distances.argmin(axis=1)
        pairs =[]
        for left in members:
            right = nearest[left]
            if left < right and right in members and nearest[right] == left:
                pairs.append((left, right))

        formed_pure_cluster = False
        for left,right in pairs:
            #mniejszy indeks przejmuje odleglosci
            distances[left] = np.minimum(distances[left], distances[right])
            distances[:, left] = distances[left]
            distances[left, left] = np.inf
            distances[right] = np.inf
            distances[:, right] = np.inf
            right_members = members.pop(right)
            if y[left]==y[right]:
                members[left] = np.concatenate((members[left], right_members))
                formed_pure_cluster = True
                yield members[left]
            else:
                #mieszany klaster nadal moze byc sasiadem
                members.pop(left)

        if not formed_pure_cluster:
            break


def _cluster_mpl(cluster, neighbors, timestamps):
    in_cluster = np.zeros(neighbors.shape[1], dtype=bool)
    in_cluster[cluster] = True
    outside = ~in_cluster
    full_rnn = outside & in_cluster[neighbors[-1]]

    mpl = timestamps[-1]
    for length, prefix_neighbors in zip(timestamps[::-1], neighbors[::-1]):
        points_to_cluster = in_cluster[prefix_neighbors]
        if not points_to_cluster[cluster].all():
            break
        if not np.array_equal(outside & points_to_cluster, full_rnn):
            break
        mpl = length
    return int(mpl)


class ECTSClassifier:

    def __init__(self, timestamps):
        self.timestamps=timestamps

    def fit(self, x, y):
        """wyznaczenie mpl"""
        x = np.array(x, dtype=np.float64)
        y = np.array(y, dtype=np.int64)
        timestamps =np.array(self.timestamps, dtype=np.int64)

        neighbors = np.empty((len(timestamps),len(x)),dtype=np.int64)
        for i, length in enumerate(timestamps):
            prefix = _normalize(x[:,:length])
            distances = cdist(prefix,prefix, metric="sqeuclidean")
            np.fill_diagonal(distances,np.inf)
            neighbors[i] = distances.argmin(axis=1)

        #odleglosci dla pelnego szeregu
        mpl =_leaf_mpls(neighbors,timestamps)
        for cluster in _pure_clusters(distances, y):
            cluster_mpl =_cluster_mpl(cluster, neighbors, timestamps)
            mpl[cluster] = np.minimum(mpl[cluster], cluster_mpl)

        self.x_train_ =x
        self.y_train_ =y
        self.timestamps_ =timestamps
        self.mpl_ =mpl
        return self

    def predict(self, x):
        """pelny klasyfikator"""
        distances = cdist(_normalize(x), _normalize(self.x_train_), metric="sqeuclidean")
        return self.y_train_[distances.argmin(axis=1)]

    def predict_early(self, x):
        """etykiety i momenty decyzji"""
        x = np.asarray(x, dtype=np.float64)
        remaining = np.arange(len(x))
        y_pred = np.empty(len(x), dtype=np.int64)
        decision_lengths = np.empty(len(x), dtype=np.int64)
        for length in self.timestamps_:
            distances = cdist(
                _normalize(x[remaining, :length]),
                _normalize(self.x_train_[:, :length]),
                metric="sqeuclidean",
            )
            nearest = distances.argmin(axis=1)
            ready = self.mpl_[nearest] <= length
            decided = remaining[ready]
            y_pred[decided] = self.y_train_[nearest[ready]]
            decision_lengths[decided] = length
            remaining = remaining[~ready]
            if not remaining.size:
                break

        return y_pred, decision_lengths
