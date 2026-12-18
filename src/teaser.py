"""teaser z poprawka treningu ml_edm"""

import numpy as np
from ml_edm.trigger import TEASER as LibraryTEASER
from scipy.stats import hmean
from sklearn.dummy import DummyClassifier


class TEASER(LibraryTEASER):
    """poprawka treningu predykcja i svm z ml_edm"""
    
    def _fit_master_clf(self, probas, correct):
        if np.count_nonzero(correct)>=3:
            return super()._fit_master_clf(probas, correct)

        features = self._generate_features(probas)
        #za malo poprawnych odraczamy decyzje
        reject = DummyClassifier(strategy="constant", constant=-1)
        return reject.fit(features, np.full(len(features), -1)), features

    def _fit(self, x_probas, y):
        labels = x_probas.argmax(axis=-1)
        classifiers = [
            self._fit_master_clf(x_probas[:, m, :], labels[:, m]==y)
            for m in range(len(self.timestamps))
        ]
        self.master_clfs, features = zip(*classifiers)

        #odrzucenie zeruje serie zmiana klasy zaczyna od 1
        streaks = np.zeros_like(labels)
        for m, (clf, x_features) in enumerate(zip(self.master_clfs, features)):
            accepted = clf.predict(x_features)==1
            streaks[:, m] = accepted
            if m>0:
                continuing = accepted & (labels[:, m] == labels[:, m - 1])
                streaks[continuing, m] += streaks[continuing, m - 1]

        best_score= np.inf
        rows =np.arange(len(y))
        for v in range(1, 6):
            stop = streaks >= v
            stop[:, -1] = True
            moments = stop.argmax(axis=1)
            predictions = labels[rows, moments]

            if self.objective == "hmean":
                accuracy = np.mean(predictions==y)
                earliness = np.mean(self.timestamps[moments])/self.max_length
                score = -hmean((accuracy, 1 - earliness))
            else:
                score = self.cost_matrices.values[moments, predictions, y].mean()

            if score<best_score:
                best_score = score
                self.best_v=v

        return self
