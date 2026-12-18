import numpy as np


def make_hours():
    return np.arange(0, 24, 3).tolist()


def vector_report(values):
    vector = np.asarray(values)
    return {
        "third": vector[2].item(),
        "last": vector[-1].item(),
        "middle": vector[2:6].tolist(),
        "every_second": vector[::2].tolist(),
        "reversed": vector[::-1].tolist(),
    }


def change_vector(values):
    vector = np.array(values, copy=True)
    vector[2:4] = 99
    vector[::2] = -1
    return vector.tolist()


def cap_above(values, limit):
    vector = np.array(values, dtype=np.result_type(np.asarray(values), limit), copy=True)
    mask = vector > limit
    vector[mask] = limit
    return vector.tolist()


def celsius_to_fahrenheit(values):
    return (np.asarray(values, dtype=float) * 9 / 5 + 32).tolist()
