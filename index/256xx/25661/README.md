# 25661: allow for rhs matrix to be passed to rref

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25661](https://github.com/sympy/sympy/issues/25661) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2023-09-08 |
| **Updated** | 2023-09-17 |

## Body

https://stackoverflow.com/questions/77061999/reducing-augmented-matrices-in-sympy/77065104#77065104 identifies the use case where someone would like to see the modified rhs obtained while reducing an arbitrary matrix. If an augmented matrix has the rref method run, it knows nothing about the semantics of the input and tries to make the top left square of the matrix an identity matrix and zeros out all values below that (with appropriate operations):
```
>>> Ab = Matrix([
[ 1,  0, x],
[-1,  1, y],
[ 0, -1, z],
[ 1,  1, t]])
>>> Ab.rref()

(Matrix([
[1, 0, 0],
[0, 1, 0],
[0, 0, 1],
[0, 0, 0]]), (0, 1, 2))
```
It would be nice if the augmented columns could be passed separately (or the size of the square be indicated) so processing would only occur in the desired columns so
```python
>>> A = Ab[:,:-1]
>>> b = Ab[:,-1]
>> A.rref(rhs=b)  # or Ab.rref(cols=2)
(Matrix([
[1, 0,              x],
[0, 1,         x + y],
[0, 0,    x + y + z],
[0, 0, -2*x - y + t]], <pivots, too>)
```
The SO issue referenced above has an answer that handles this and uses the rank of the A matrix to determine the size of the identity matrix to stack onto A (with zeros above it) before processing.
