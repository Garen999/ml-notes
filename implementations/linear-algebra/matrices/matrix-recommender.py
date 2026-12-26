import numpy as np

movies = np.array([
    [0.9, 0.1, 0.0],
    [0.2, 0.8, 0.1],
    [0.1, 0.2, 0.9],
    [0.7, 0.3, 0.1],
    [0.3, 0.5, 0.4]
])

movie_names = [
    "Movie A",
    "Movie B",
    "Movie C",
    "Movie D",
    "Movie E"
]

user_preferences = np.array([0.8, 0.2, 0.1])


def matrix_dimensions(matrix):
    '''Returns the dimensions of a matrix'''
    return matrix.shape


def matrix_transpose(matrix):
    '''Transposes a matrix'''
    pass

print(matrix_transpose(movies))