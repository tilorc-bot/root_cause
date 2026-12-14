# 31107: [Architecture] Negative indices in MatrixExpr.__getitem__ are never normalized, causing silent wrong results and broken derivatives across all MatrixExpr subclasses

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31107](https://github.com/sympy/sympy/issues/31107) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-14 |
| **Updated** | 2026-12-09 |

## Body

### Problem Description

In `sympy.matrices.expressions`, negative index normalization is completely missing from `MatrixExpr.__getitem__`. 

While `MatrixExpr.valid_index` explicitly permits negative indices (`i >= -self.rows`), `MatrixExpr.__getitem__` forwards the raw negative indices directly to `_entry(i, j)` and `MatrixElement`. Because virtually all `_entry` implementations across `MatrixExpr` subclasses (e.g. `Identity`, `FunctionMatrix`, `MatrixSlice`, `MatMul`, `BlockMatrix`) assume non-negative $0$-based indices $[0, \text{rows}-1]$, passing negative indices produces **silent mathematically incorrect results, corrupted slice extractions, broken derivatives, and false algebraic inequalities**.

---

### Minimal Reproducible Examples

#### 1. Silent Wrong Values: `Identity`
In an identity matrix of any dimension, the bottom-right element (index `(-1, -1)` or flat index `-1`) is $1$. Instead, it evaluates to $0$:
```python
from sympy import Identity

I3 = Identity(3)

print("I3[-1, 2] :", I3[-1, 2])              # Output: 0  (Expected: 1)
print("I3[-1, -1]:", I3[-1, -1])             # Output: 0  (Expected: 1)
print("Flat I3[-1]:", I3[-1])                # Output: 0  (Expected: 1)
print("Explicit   :", I3.as_explicit()[-1, 2]) # Output: 1
```
*Cause:* `Identity._entry` returns `KroneckerDelta(i, j)`. With un-normalized negative indices, `KroneckerDelta(-1, 2)` evaluates to `0`.

---

#### 2. Out-of-Bounds Lambda Evaluation: `FunctionMatrix`
`FunctionMatrix` passes raw negative coordinates to its Lambda expression:
```python
from sympy import FunctionMatrix, Lambda, symbols
i, j = symbols('i j')

FM = FunctionMatrix(3, 3, Lambda((i, j), i + 10*j))

print("FM[-1, 0] :", FM[-1, 0])              # Output: -1 (Expected: 2)
print("Explicit  :", FM.as_explicit()[-1, 0]) # Output: 2
```
*Cause:* Row `-1` of a 3-row matrix is index `2`. `FM` evaluated `Lambda` at `i = -1`, completely violating the $0$-indexed domain.

---

#### 3. Corrupted Sub-matrix Coordinates: `MatrixSlice`
Negative indices on a `MatrixSlice` compute wrong offsets from the slice's `rowslice.start`:
```python
from sympy import MatrixSymbol

Xs = MatrixSymbol('Xs', 10, 10)
sub = Xs[2:5, 3:6]  # 3x3 submatrix covering rows 2..4, cols 3..5

print("sub[-1, -1]:", sub[-1, -1])              # Output: Xs[1, 2]  (Expected: Xs[4, 5])
print("Explicit   :", sub.as_explicit()[-1, -1]) # Output: Xs[4, 5]
```
*Cause:* `MatrixSlice._entry(i, j)` computes `self.parent[i + self.rowslice.start, j + self.colslice.start]`. Because `i = -1` is not normalized to `2`, it calculates `2 + (-1) = 1`, reading an element outside and above the slice!

---

#### 4. Broken Calculus & Matrix Element Differentiation
For a $2 \times 2$ matrix, index `-1` and index `1` refer to the **exact same matrix element**:
```python
from sympy import MatrixSymbol

W = MatrixSymbol('W', 2, 2)

# Row -1 is row 1:
print("W[-1, 0]          :", W[-1, 0])           # Output: W[-1, 0]
print("W[1, 0]           :", W[1, 0])            # Output: W[1, 0]
print("W[-1, 0].diff(W[1, 0]):", W[-1, 0].diff(W[1, 0])) # Output: 0  (Expected: 1!)
print("Equality          :", W[-1, 0] == W[1, 0]) # Output: False (Expected: True!)
print("Difference        :", W[-1, 0] - W[1, 0])  # Output: W[-1, 0] - W[1, 0] (Expected: 0)
```
*Cause:* Differentiation and simplification treat `MatrixElement(W, -1, 0)` and `MatrixElement(W, 1, 0)` as independent variables because negative indices are preserved inside `MatrixElement`.

---

#### 5. Divergent Matrix Multiplication Sums: `MatMul`
```python
from sympy import MatrixSymbol, Matrix

A = MatrixSymbol('A', 3, 3)
B = MatrixSymbol('B', 3, 3)

print("Symbolic (A*B)[-1, 0]:", (A * B)[-1, 0])
# Output: A[-1, 0]*B[0, 0] + A[-1, 1]*B[1, 0] + A[-1, 2]*B[2, 0]
# Expected: A[2, 0]*B[0, 0] + A[2, 1]*B[1, 0] + A[2, 2]*B[2, 0]
```

---

### Root Cause in `sympy/matrices/expressions/matexpr.py`

In `sympy/matrices/expressions/matexpr.py`:

Lines 287-308:
```python
    def valid_index(self, i, j):
        def is_valid(idx):
            return isinstance(idx, (int, Integer, Symbol, Expr))
        return (is_valid(i) and is_valid(j) and
                (self.rows is None or
                (i >= -self.rows) != False and (i < self.rows) != False) and
                (j >= -self.cols) != False and (j < self.cols) != False)

    def __getitem__(self, key):
        ...
        if isinstance(key, tuple) and len(key) == 2:
            i, j = key
            if isinstance(i, slice) or isinstance(j, slice):
                from sympy.matrices.expressions.slice import MatrixSlice
                return MatrixSlice(self, i, j)
            i, j = _sympify(i), _sympify(j)
            if self.valid_index(i, j) != False:
                return self._entry(i, j)
            else:
                raise IndexError("Invalid indices (%s, %s)" % (i, j))
```

And lines 318-323 for flat indexing:
```python
            key = _sympify(key)
            i = key // cols
            j = key % cols
            if self.valid_index(i, j) != False:
                return self._entry(i, j)
```

`valid_index` explicitly validates that $i \ge -\text{rows}$ and $j \ge -\text{cols}$, but `__getitem__` **never shifts negative indices to $i + \text{rows}$ / $j + \text{cols}$**. 

By contrast, `MatrixBase` (dense and sparse matrices) normalizes negative indices immediately:
```python
if i < 0:
    i += self.rows
if j < 0:
    j += self.cols
```

---

### Architectural Solution

In `MatrixExpr.__getitem__`:
1. When indices $i, j$ are integers or expressions where `(i < 0) == True`:
   ```python
   if (i < 0) == True and self.rows is not None:
       i = i + self.rows
   if (j < 0) == True and self.cols is not None:
       j = j + self.cols
   ```
2. For symbolic dimensions (e.g. `n x m` symbols), negative integer offsets can normalize symbolically ($i \to i + n$), ensuring `X[-1, 0]` constructs `MatrixElement(X, n - 1, 0)`.
3. In single/flat indexing, ensure `key < 0` is normalized against `self.rows * self.cols` before divmod.

This restores consistency between `MatrixExpr` and `MatrixBase`, eliminates silent numerical errors in `Identity`/`FunctionMatrix`/`MatrixSlice`, and fixes equivalence and differentiation for `MatrixElement`.

