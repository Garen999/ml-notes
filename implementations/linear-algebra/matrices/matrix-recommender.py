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
    transposed_matrix = []

    for i in range(matrix.shape[1]):
        transposed_matrix.append(matrix[:, i])

    return np.array(transposed_matrix)


def matrix_addition(matrix1, matrix2):
    '''Adds two matrices together'''
    if matrix1.shape == matrix2.shape:
        return matrix1 + matrix2
    else:
        print("ERROR")


def matrix_multiplication(matrix1, matrix2):
    '''Multiplies two matrices together'''
    product_matrix = []

    if matrix1.shape[1] == matrix2.shape[0]:

        for i in range(matrix1.shape[1]):

            row = []

            for j in range(matrix2.shape[0]):

                row.append(np.dot(matrix2[i], matrix1[:, j]))

            product_matrix.append(row)

        return np.array(product_matrix)
    else:
        print("Error")

print(matrix_multiplication(movies, user_preferences))