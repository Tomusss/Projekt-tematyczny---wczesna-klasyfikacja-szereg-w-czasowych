"""metryki uzywane w projekcie"""

import numpy as np
from sklearn.metrics import f1_score


def evaluate_predictions(y_true, y_pred, decision_lengths, series_length, n_classes):
    """metryki dla etykiet i momentow decyzji"""

    y_true =np.asarray(y_true)
    y_pred =np.asarray(y_pred)
    fractions =np.asarray(decision_lengths)/series_length

    accuracy = float(np.mean(y_pred==y_true))
    earliness = float(np.mean(fractions))
    earliness_gain = 1-earliness
    if earliness_gain+accuracy == 0:
        hm = 0.0
    else:
        hm = 2*earliness_gain*accuracy/(earliness_gain + accuracy)

    f1 = f1_score(y_true, y_pred,labels=np.arange(n_classes),
                  average="macro", zero_division=0)

    return {
        "n_samples": len(y_true),
        "accuracy": accuracy,
        "earliness": earliness,
        "hm": hm,
        "f1-score": float(f1),
        "median_earliness": float(np.median(fractions)),
    }
