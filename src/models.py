"""klasyfikatory i triggery z ml_edm"""

from aeon.classification.dictionary_based import WEASEL
from aeon.transformations.collection import Normalizer, Tabularizer
from aeon.transformations.collection.convolution_based import MiniRocket
from ml_edm.classification import ClassifiersCollection
from ml_edm.cost_matrices import CostMatrices
from ml_edm.early_classifier import EarlyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import RidgeClassifierCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler


def fit_minirocket_ridge_bank(x, y, timestamps, seed):
    """minirocket i ridge na prefiksach"""
    classifiers=[]
    for t in timestamps:
        steps = [Normalizer()]
        if t<9:
            steps.append(Tabularizer())
        else:
            steps.extend([
                MiniRocket(n_kernels=1008, random_state=seed, n_jobs=1),
                StandardScaler(with_mean=False),
            ])
        features=make_pipeline(*steps).fit(x[:, :t], y)
        classifiers.append(make_pipeline(
            FunctionTransformer(features.transform),
            RidgeClassifierCV(),
        ))

    return ClassifiersCollection(
        timestamps=timestamps,
        classifiers=classifiers,
        min_length=1,
        calibration=True,
        random_state=seed,
    ).fit(x, y)


def fit_weasel_bank(x, y, timestamps, seed):
    """weasel na prefiksach"""
    classifier=make_pipeline(
        Normalizer(),
        WEASEL(window_inc=1, support_probabilities=True, random_state=seed),
    )
    return ClassifiersCollection(
        timestamps=timestamps,
        base_classifier=classifier,
        min_length=1,
        calibration=False,
        random_state=seed,
    ).fit(x, y)


def hgb_bank(timestamps, seed):
    """hgb na prefiksach"""
    classifier = make_pipeline(
        Normalizer(), Tabularizer(), HistGradientBoostingClassifier(random_state=seed),
    )
    return ClassifiersCollection(
        timestamps=timestamps,
        base_classifier=classifier,
        min_length=1,
        calibration=False,
        random_state=seed,
    )


def make_model(trigger, bank, n_classes, alpha=0.5, seed=42):
    """polaczenie bazy triggera i kosztow"""
    timestamps = bank.timestamps
    costs=CostMatrices(
        timestamps=timestamps,
        n_classes=n_classes,
        misclf_cost=1.0,
        delay_cost=timestamps/timestamps[-1],
        alpha=alpha,
    )
    return EarlyClassifier(
        chronological_classifiers=bank,
        trigger_model=trigger,
        cost_matrices=costs,
        prefit_classifiers=True,
        random_state=seed,
    )
