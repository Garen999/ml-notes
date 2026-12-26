## Euclidean Distance
Euclidean distance is the straight line distance between two points in a plane 

### 2D
$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$

### nD
$d = \sqrt{\sum_{i=1}^{n} (x_{2i} - x_{1i})^2}$

## Cosine Similarity
Cosine similarity measures the similarity between two non-zero vectors

$(A, B) = \frac{A \cdot B}{\|A\| \times \|B\|}$

Dissimilariy = 1 - Cosine similarity

Cosine similarity is measured in $\theta$
- if $\theta$ = 0, the two vectors overlap, proving they are similar
- if $\theta$ = 90, the two vectors are dissimilar

## Python Vector Operations

### Vector Addition and Subtraction
```
import numpy as np

a = np.array([2, 3])
b = np.array([1, 4])

add = a + b
sub = a - b
```

### Scalar Multiplication
```
import numpy as np

a = np.array([1, 2, 3])
scalar = 3

res = scalar * a
```

### Dot Product
```
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

prod = np.dot(a, b)
```

### Cross Product
```
import numpy as np

c = np.array([1, 2, 3])
d = np.array([4, 5, 6])

prod = np.cross(c, d)
```

### Unit Vector
```
import numpy as np

vector = np.array([1, 2, 3])

unit_vector = np.linalg.norm(vector)
```

## Vector Norms
A vector norm is a function that assigns a non-negative length to a vector in n-dimensional space

|v| and ||v|| can be used interchangably but ||v|| in preffered in linear algebra and machine learning to avoid ambiguity

### Properties
- $||x|| > 0$ if $x \neq 0$
- ||x|| = 0 if x = 0
- $|kx| = |k| \cdot |x|$ for any scalar k
- $|x + y| \leq |x| + |y|$
  
### Mannhattan (or Taxicab) Norm
$\|\mathbf{v}\|_1 = \sum_i |v_i|$

Measures the magnitude of a vector by summing the absolute value of its components

### Euclidean Norm
$\qquad \|\mathbf{v}\|_2 = \sqrt{\sum_i v_i^2}$

A measure of the magnitude of a vector, calculated as the square root of the sum of thhe squares of its components

### Infinity (or Max) Norm
$\qquad \|\mathbf{v}\|_\infty = \max_i |v_i|$

Measures the size of a vector by taking the largest absolute value among its components

## Unit Vector
$\mathbf{u} = \frac{\mathbf{v}}{\|\mathbf{v}\|}$

A unit vector is a vector of magnitude 1 that is commonly used to denote direction

## Linear Indpendence
A set of vectors are linearly independent if no vector in the set can be expressed as a linear combination of the other vectors in the set

### Mathematical Definition
Vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ are linearly independent when the only combination that vanishes is the trivial one:

$c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k = 0 \implies c_1 = \cdots = c_k = 0$

Equivalently, none of them is a linear combination of the others.

### Criteria
For a set of vectors in n-dimensional space, create a matrix M with each column corresponding to a vector in the set

Calculate M's determinant:
- If it isn't zero the vectors are linearly independent 
- If it is zero the vectors are linear dependent

## Python
### Create Vector
```
import numpy as np

vector = np.array([170, 65])
```

### Add a value to a Vector
```
import numpy as np

vector = np.array([])

vector = np.append(vector, 3) # this creates a new vector so you must assign it to the original vector
```

### Find Shape of Vector
```
import numpy as np

vector = np.array([1, 2, 3])

shape = vector.shape # this is a tuple of rows, columns
```

### Sort a list by value
```
import numpy as np

dictionary = {A: 1, B: 5, C: 2, D: 4}

keys = list(dictionary.keys())
values = list(dictionary.values())

idx = np.argsort(values)

sorted_dictionary = {keys[i]: values[i] for i in idx}
```

### Reverses the order of an array
```
import numpy as np

array = np.arange(5)

array = np.flip()
```

### Generate Random Vector of floats from 0 to 1
Choose size of vector
```
from numpy import random

x = random.rand(2, 5)
```

### Generate Random Vector of integers
Choose range of numbers that can be selected

Choose size of width
```
from numpy import random

x=random.randint(100, size=(2, 5))
```