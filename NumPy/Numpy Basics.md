

#  NumPy 

---

## 1. Introduction to NumPy

* **NumPy (Numerical Python)** is a powerful library for numerical computing in Python.
* Provides **multidimensional array object** (`ndarray`) which is faster and more memory-efficient than Python lists.
* Used in **data science, AI/ML, image processing, simulations, and statistics**.

🔹 Install:

```bash
pip install numpy
```

🔹 Import:

```python
import numpy as np
```

---

## 2. NumPy Array Basics

### Creating Arrays

```python
arr = np.array([1, 2, 3])        # 1D array
arr2 = np.array([[1, 2], [3, 4]])  # 2D array
arr3 = np.array([1, 2, 3], dtype=float)  # specify datatype
```

### Special Arrays

```python
np.zeros((2, 3))     # 2x3 array of zeros
np.ones((3, 3))      # 3x3 array of ones
np.eye(3)            # Identity matrix
np.full((2, 2), 7)   # Fill with 7
np.arange(0, 10, 2)  # [0, 2, 4, 6, 8]
np.linspace(0, 1, 5) # [0, 0.25, 0.5, 0.75, 1]
```

---

## 3. Array Attributes

```python
a = np.array([[1,2,3],[4,5,6]])
a.shape      # (2, 3)
a.ndim       # 2 (dimensions)
a.size       # 6 (total elements)
a.dtype      # int64
a.itemsize   # size of each element in bytes
```

---

## 4. Indexing & Slicing

```python
a = np.array([10,20,30,40,50])
a[0]       # 10
a[-1]      # 50
a[1:4]     # [20,30,40]
a[:3]      # [10,20,30]

b = np.array([[1,2,3],[4,5,6]])
b[0,1]     # 2
b[:,1]     # [2,5] (all rows, col 1)
b[1,:]     # [4,5,6] (row 1)
```

Boolean indexing:

```python
a = np.array([1,2,3,4,5])
a[a > 3]   # [4,5]
```

---

## 5. Array Operations

### Arithmetic

```python
a = np.array([1,2,3])
b = np.array([4,5,6])
a + b      # [5,7,9]
a * b      # [4,10,18]
a / b      # [0.25,0.4,0.5]
```

### Universal Functions (ufuncs)

```python
np.sqrt(a)       # square root
np.exp(a)        # exponential
np.log(a)        # logarithm
np.sin(a)        # sine
np.mean(a)       # average
np.sum(a)        # sum
np.max(a)        # maximum
np.min(a)        # minimum
np.argmin(a)     # index of min
np.argmax(a)     # index of max
```

---

## 6. Reshaping & Transpose

```python
a = np.arange(6)          # [0 1 2 3 4 5]
a.reshape(2,3)            # [[0 1 2], [3 4 5]]
a.ravel()                 # flatten to 1D
a.T                       # transpose
```

---

## 7. Concatenation & Splitting

```python
a = np.array([[1,2],[3,4]])
b = np.array([[5,6]])

np.concatenate((a,b), axis=0)
# [[1,2],[3,4],[5,6]]

np.hstack((a,b.T)) # horizontal stack
np.vstack((a,b))   # vertical stack

np.split(np.arange(9), 3)   # split into 3 arrays
```

---

## 8. Broadcasting

* Allows operations on arrays of different shapes.

```python
a = np.array([1,2,3])
b = 2
a + b   # [3,4,5]
```

---

## 9. Random Module

```python
np.random.seed(42)       # reproducibility
np.random.rand(3)        # [0.37,0.95,0.73]
np.random.randint(1,10,5)# random ints
np.random.randn(2,3)     # normal distribution
np.random.choice([1,2,3,4]) # random choice
```

---

## 10. Linear Algebra

```python
a = np.array([[1,2],[3,4]])
b = np.array([[5,6],[7,8]])

np.dot(a,b)        # matrix multiplication
np.linalg.inv(a)   # inverse
np.linalg.det(a)   # determinant
np.linalg.eig(a)   # eigenvalues & vectors
```

---

## 11. Useful Functions

```python
np.unique([1,2,2,3])       # [1,2,3]
np.sort([3,1,2])           # [1,2,3]
np.argsort([3,1,2])        # [1,2,0]
np.where(a > 2)            # indices of condition
np.all(a > 0)              # check all
np.any(a > 2)              # check any
```

---

## 12. Copying Arrays

```python
a = np.array([1,2,3])
b = a           # no copy (reference)
c = a.copy()    # deep copy
```

---

## 13. Memory & Performance

* NumPy arrays are stored in **contiguous memory blocks**, unlike Python lists.
* Operations are **vectorized** → much faster.

---

## 14. Applications of NumPy

* Data preprocessing (AI/ML, Pandas integration)
* Image processing (OpenCV, PIL use NumPy arrays)
* Scientific simulations
* Linear algebra, Fourier transforms
* Probability & Statistics

