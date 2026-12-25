## What is a Vector?
- A mathematical object with magnitude and direction
- An ordered list of numbers where each number represents a feature
  
## How are Vectors used in Machine Learning Models?
- Input:
  - All data must be converted into numerical form
  - Organised as vectors so that models can process them efficiently
- Model:
  - Rely on vector and matrix operations
  - Linear algebra operations help update model parameters and improve accuracy
- Outputs:
  - Can be numbers, categories or vectors
  - Vectors are used for similarilty, clustering or further predictions

## Types of Vectors
- Row Vector
  - 1D array
$$v = [1, 2, 3]$$
- Column Vector
  - 1D array
$$\mathbf{v} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$$
- Zero Vector
  - All elements are zeros
  - Used for solving optimisation problems and as the origin in vector spaces
- Unit Vector
  - Mgnitude 1
  - Frequently used to denote direction
  - |v| is the magnitude of v
  $$u = \frac{v}{|v|}$$
- Sparse Vector
  - Primarily zeros
  - Used for text analysis and recommendation systems
- Dense Vector
  - Primarily non-zero values
  - Used for image processing and deep learning

## What is the importance of Vectors in Machine Learning?
- Feature Representation:
  - Vectors are used to reprsent data points in numerical form
- Distance and Similarity measures:
  - Similarility between data points is normally calculated in machine learning by vector distance measures:
    - Euclidean Distance
      - Measure of straight line distance between 2 points
  $$ d = \sqrt{(x^[2] )}

## Creating a Vector
```
import numpy as np
vector = np.array([])
```
