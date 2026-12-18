"""Dane ucr podzial na train i prefiksy"""

import numpy as np
from aeon.datasets import load_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


def _load_split(name, split, data_dir):
    x, y= load_classification(name, split=split, extract_path=data_dir, return_metadata=False)
    if not isinstance(x, np.ndarray) or x.ndim!=3 or x.shape[1]!=1:
        raise ValueError(f"{name}: wymagane szeregi jednokanałowe o stałej długości.")
    return x[:, 0, :], y


def load_dataset(name, n_timestamps=20, data_dir="data"):
    """wczytanie train i test"""
    x_train, y_train = _load_split(name,"train",str(data_dir))
    x_test, y_test = _load_split(name,"test",str(data_dir))
    if x_train.shape[1] !=x_test.shape[1]:
        raise ValueError(f"{name}: różne długości TRAIN i TEST.")

    encoder=LabelEncoder()
    y_train = encoder.fit_transform(y_train)
    y_test = encoder.transform(y_test)
    if len(encoder.classes_)<2:
        raise ValueError(f"{name}: wymagane co najmniej dwie klasy.")

    timestamps=make_timestamps(x_train.shape[1], n_timestamps)
    return x_train, x_test, y_train, y_test, timestamps


def make_splits(y_train, seed=42):
    """podzial train 60 20 20"""
    y_train = np.asarray(y_train)
    indices = np.arange(len(y_train), dtype=np.int64)
    fit_idx, val_idx = train_test_split(
        indices, test_size=0.2, stratify=y_train, random_state=seed
    )
    base_idx, trigger_idx = train_test_split(
        fit_idx, test_size=0.25, stratify=y_train[fit_idx], random_state=seed
    )

    n_classes = len(np.unique(y_train))
    for idx in (base_idx, trigger_idx, val_idx):
        if len(np.unique(y_train[idx])) != n_classes:
            raise ValueError("Brakuje klasy w podziale TRAIN.")

    return np.sort(base_idx), np.sort(trigger_idx), np.sort(val_idx)


def make_timestamps(series_length, n_steps=20):
    if series_length<1 or n_steps < 1:
        raise ValueError("Długość szeregu i liczba kroków muszą być dodatnie.")

    steps = np.arange(1, n_steps + 1)
    return np.unique(np.ceil(steps * series_length / n_steps).astype(np.int64))


def load_experiment(name, n_timestamps=20, seed=42, evaluate_on_test=False,
                    min_prefix=1, data_dir="data"):
    """dane do eksperymentu"""
    x_train, x_test, y_train, y_test, timestamps = load_dataset(name, n_timestamps, data_dir)
    timestamps = timestamps[timestamps >= min_prefix]
    if len(timestamps)==0:
        raise ValueError(f"{name}: brak prefiksów o długości co najmniej {min_prefix}.")

    base_idx, trigger_idx, val_idx = make_splits(y_train, seed)
    reference_idx = np.sort(np.concatenate((base_idx, trigger_idx)))

    if evaluate_on_test:
        split, x_eval, y_eval = "test", x_test, y_test
    else:
        split, x_eval, y_eval = "validation", x_train[val_idx], y_train[val_idx]

    return {
        "dataset_name": name,
        "x_train": x_train, "y_train": y_train,
        "n_classes": len(np.unique(y_train)),
        "series_length": x_train.shape[1], "timestamps": timestamps,
        "base_idx": base_idx, "trigger_idx": trigger_idx,
        "x_ref": x_train[reference_idx], "y_ref": y_train[reference_idx],
        "split": split, "x_eval": x_eval, "y_eval": y_eval,
    }
