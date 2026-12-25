## Vector Norms
A vector norm is a function that assigns a non-negative length to a vector in n-dimensional space

### Vector Norm Properties:
- ||x|| > 0 if x != 0
- ||x|| = 0 if x = 0
- |kx| = |k| . |x| for any scalar k
- |x + y| <= |x| + |y|
  
### Mannhattan (or Taxicab) Norm
$$\|\mathbf{v}\|_1 = \sum_i |v_i|$$
Measures the magnitude of a vector by summing the absolute value of its components

### Euclidean Norm
$$\qquad \|\mathbf{v}\|_2 = \sqrt{\sum_i v_i^2}$$
A measure of the magnitude of a vector, calculated as the square root of the sum of thhe squares of its components

### Infinity (or Max) Norm
$$\qquad \|\mathbf{v}\|_\infty = \max_i |v_i|$$
Measures the size of a vector by taking the largest absolute value among its components

## Linear Indpendence
A set of vectors are linearly independent if no vector in the set can be expressed as a linear combination of the other vectors in the set

### Mathematical Definition
Vectors $\mathbf{v}_1, \dots, \mathbf{v}_k$ are linearly independent when the only combination that vanishes is the trivial one:

$$c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \cdots + c_k\mathbf{v}_k = 0 \implies c_1 = \cdots = c_k = 0$$

Equivalently, none of them is a linear combination of the others.

### Criteria
For a set of vectors in n-dimensional space, create a matrix M with each column corresponding to a vector in the set

Calculate M's determinant:
- If it isn't zero the vectors are linearly independent 
- If it is zero the vectors are linear dependent