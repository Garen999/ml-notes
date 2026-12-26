import numpy as np
import math

# dataset that stores the action, comedy, romance features for each movie
movies = {
    "Movie A": np.array([0.9, 0.1, 0.0]),
    "Movie B": np.array([0.2, 0.8, 0.1]),
    "Movie C": np.array([0.1, 0.2, 0.9]),
    "Movie D": np.array([0.7, 0.3, 0.1]),
    "Movie E": np.array([0.3, 0.5, 0.4])
}

# adds 10 random movies to the dataset
ascii_value = 70

for i in range(10):
    movies["Movie " + str(chr(ascii_value))] = np.random.rand(3)
    ascii_value += 1

# user's preference to each feature
print("Rate How much you like each genre from 1-10")

user_preferences = np.array([])

def input_validation(feature, features):
    '''Recieves and validates user preferences'''
    while True:
        score = int(input(f"{feature}: "))

        if score >= 1 and score <= 10:
            break
        else:
            print("Enter a value between 1 and 10")
    
    features = np.append(features, score / 10)

    return features

user_preferences = input_validation("Action", user_preferences)
user_preferences = input_validation("Comedy", user_preferences)
user_preferences = input_validation("Romance", user_preferences)

def euclidean_norm(vector):
    '''Calculates the Euclidean Norm of a vector'''
    magnitude = 0

    for i in range(vector.shape[0]):
        magnitude += (vector[i] ** 2)

    return math.sqrt(magnitude)


def dot_product(vector1, vector2):
    '''Calculates the dot product between two vectors'''
    res = 0

    for i in range(vector1.shape[0]):
        res += (vector1[i] * vector2[i])

    return res


def normalise_vector(vector):
    '''Converts a vector into a unit vector'''
    magnitude = euclidean_norm(vector)

    if magnitude == 0:
        return vector
    else:
        return vector / euclidean_norm(vector) 


def cosine_similarity(vector1, vector2, function_types):
    '''Caclulates the cosine similarity between two vectors'''
    if function_types == "custom":
        return dot_product(normalise_vector(vector1), normalise_vector(vector2))
    elif function_types == "built-in":
        return np.dot(np.linalg.norm(vector1), np.linalg.norm(vector2))


# assigns each movie its similarity to the user's preferences
movie_similarities = {}

for movie, features in movies.items():
    movie_similarities[movie] = cosine_similarity(user_preferences, features, "built-in") # can swap between built-in and custom functions

# creates a list for the movie names and a list for the the movie similarity to user's prefences values
movie_names = list(movie_similarities.keys())
movie_preferences = list(movie_similarities.values())

# sorts the movies by how close they are to the user's preferences
sorted_indices = np.argsort(movie_preferences)
sorted_indices_descending = np.flip(sorted_indices)
sorted_movie_similarities = {movie_names[i]: movie_preferences[i] for i in sorted_indices_descending}

rank = 1

# outputs 
print("Movie Recommendations")

for movie_name, movie_preference in sorted_movie_similarities.items():
    print(f"{rank}. {movie_name} - {movie_preference}")
    rank += 1