import numpy as np


def make_table(rows, columns):
    matrix = np.arange(rows * columns).reshape(rows, columns)
    return matrix.tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    matrix = np.array(matrix)
    return matrix[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrix_new = np.array(matrix).copy()
    matrix_new[row_start:row_stop, column_start:column_stop] = value
    return matrix_new.tolist()


def matrix_vector_product(matrix, vector):
    result = np.array(matrix) @ np.array(vector)
    return result.tolist()


def matrix_multiply(left, right):
    result = np.array(left) @ np.array(right)
    return result.tolist()


def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()


def solve_system(matrix, vector):
    solution = np.linalg.solve(matrix, vector)
    return solution.round(6).tolist()


def tensor_channel_mean(tensor):
    return np.array(tensor).mean(axis=-1).tolist()


def point_distance(first, second):
    difference = np.array(first) - np.array(second)
    return round(float(np.linalg.norm(difference)), 6)
