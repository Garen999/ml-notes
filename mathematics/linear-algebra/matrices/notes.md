## Define Matrix in Python
```
import numpy as np

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
```

## Types
$I_{n}$ (Identity) is all zeros with n on the diagonal

O (Zero or Null) is all zeros

## Python Matrix Arithmetic

### Matrix Addition, Subtraction and Division
Requires two matrices of the same order

Adds/Subtracts/Divides corresponding elements of each matrix using normal python arithmetic operators
```
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

Add = A + B
Sub = A - B
Integer_Divide = A // B
Float_Divide = A / B
```

### Vector/Matrix Multiplication (Dot Product)
Multiplies rows of the first matrix with the columns of the second matrix, so the number of columns in the first matrix must be equal to the number of rows in the second matrix

Matrices are not commutative, so AB $\neq$ BA

Same process for multiplying a matrix with a vector but the vector has to act as the second matrix as a vector always has 1 column
```
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

C = A.dot(B) # Equivalent to A @ B
```

### Scalar Multiplication
Each element in the matrix is multiplied by the scalar number
```
import numpy as np
A = np.array([[1,2],[3,4]])
b = 2

C = A * b
```

## Trace
The trace of a matrix is the sum of the diagonal elements in a square matrix

$tr(A) = a_{11} + a_{22} + a_{33} + \cdots + a_{nn} \quad \text{or} \quad trace(A) = \sum_{n=1}^{n} A_{nn}$

### Properties
Considering two square matrices A and B of the same order (dimensions)
- tr(A) + tr(B) = tr(A + B)
- $tr(A) = tr(A^{T})$
- tr(kA) = k tr(A)
- tr(AB) = tr(BA)
- $tr(I_{n}) = n$
- tr(O) = 0

## Inverse
The inverse of a square matrix $A$ is the matrix $A^{-1}$

$AA^{-1} = I$

For a $2 \times 2$ matrix:

$A^{-1} = \frac{1}{\det(A)} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}, \qquad A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$

## Elementary Operations
Elementary operations are reversible transformations that preserve rank

### Row/Column Swap
$R_i \leftrightarrow R_j$

swaps the position of the elements in two rows/columns in a matrix

### Row/Column Scaling

$R_i \rightarrow kR_i, k \neq 0$

multiplies the elements in a row/column with a non-zero constant

### Row/Column Replacement

$R_i \rightarrow R_i + kR_j$ 

adds elements in a row/column to the corresponding elements in another row/column, here only the elements in the row/column being added to changes

## Rank
The rank of a matrix is the maximum number of linearly independent row or columns in a matrix 

Row rank = Column rank

The rank determines the dimensionality of the vector space formed by the rows or columns of the matrix (the unique information that the matrix contains)

Denoted using $\rho(A)$

### Nullity
Every column contributes to the rank (it's linear independent) or falls into the null space (it's linear dependent)

The nullity of a matrix is the number of vectors in the null space

#### Rank Nullity Theorem
Total Columns in a matrix = Rank + Nullity

### Minor Method
- Calculate the determinant of the matrix
  - If the determinant $\neq$ 0, the rank of the matrix = the order of the matrix, so a square matrix is only invertible if it has a full rank
  - If the determinant = 0, the rank of the matrix = the order of the maximum non-zero minor of the matrix

#### Row/Column Echelon Form
- The leftmost non-zero column of the matrix becomes the pivot
- If needed uses row swap to bring a non-zero entry to the top of this column
- Uses row replacement to make all entries below the pivot zero
- Move to the next row and next column
- The number of non-zero rows is the rank

### Normal Form
A matrix is in normal form if it can be reduced to the form

$\begin{bmatrix} I_r & 0 \\ 0 & 0 \end{bmatrix}$

$I_{r}$ represents the identity matrix of order r

If a matrix can be converted to its normal form, its rank is r

### Properties
- Rank $\leq$ min(m, n) for a m x n matrix
- Rank of a matrix is equal to the number of non-zero rows if it is in echelon form
- $Rank(A) = Rank(A^{T})$
- $Rank(I_{n}) = n$
- Rank < Order for a singular matrix
- Rank < min(m, n) if it is a rectangular matrix of order m x n
- Rank(O) = 0