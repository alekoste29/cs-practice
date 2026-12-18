import numpy as np
from pprint import pprint

def make_hours ():
    return np.arange(0.0,22.0,3.0).tolist()

def vector_report(values):
    values = np.array(values)
    values = vallues.astype(float).tolist()
    return {
        'third': values[2],
        'last' : values[-1],
        'middle': values[2:6].tolist(),
        'every_second' : values[::2].tolist(),
        'reversed' : values[::-1].tolist()
    }

def change_vector(values):
    val_copy = values.copy()
    val_copy[2:4] = 99
    val_copy[::2] = -1
    return val_copy

def cap_above(values, limit):
    val_copy2 = values.copy()
    mask = val_copy2 > limit
    val_copy2[mask] = limit
    return val_copy2

def celsius_to_fahrenheit(values):
    return values * 9 / 5 + 32

limit = 10
vector = make_hours()
vector_new = change_vector(vector)
vector_new2 = cap_above(vector_new, limit)
vector_new3 = celsius_to_fahrenheit(vector_new)


print(vector)
print(vector_new)
print(vector_new2)
print(vector_new3)
pprint(vector_report(vector))
