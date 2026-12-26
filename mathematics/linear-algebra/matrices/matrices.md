## Types
$I_{n}$ (Identity) is all zeros with n on the diagonal

O (Zero or Null) is all zeros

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

## Rank
The rank of a matrix is the maximum number of linearly independent row or columns in a matrix 

Row rank = Column rank

The rank determines the dimensionality of the vector space formed by the rows or columns of the matrix (the unique information that the matrix contains)

Denoted using $\rho(A)$

The rank of the matrix cannot exceed the smaller number out of the number of rows and the number of columns

### Nullity
Every column contributes to the rank (it's linear independent) or falls into the null space (it's linear dependent)

The nullity of a matrix is the number of vectors in the null space

#### Rank Nullity Theorem
Total Columns in a matrix = Rank + Nullity

### Minor Method
- Calculate the determinant of the matrix
  - If the determinant $\neq$ 0, the rank of the matrix = the order of the matrix
  - If the determinant = 0, the rank of the matrix = the order of the maximum non-zero minor of the matrix

### Elementary Operations
Elementary operations are reversible transformations that preserve rank

- Row/Column Swap
- Row/Column Scaling
- Row/Column Replacement

#### Row/Column Echelon Form
- The leftmost non-zero column of the matrix becomes the pivot
- If needed swap rows to bring a non-zero entry to the top of this column
- Use row replacement to make all entries below the pivot zero
- Move to the next row and next column
- The number of non-zero rows is the rank

#### Normal Form

### Properties
