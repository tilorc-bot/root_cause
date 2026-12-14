# 29967: _array_diag2contr_diagmatrix raises ValueError after processing multiple diagonal pairs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29967](https://github.com/sympy/sympy/issues/29967) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-27 |
| **Updated** | 2026-06-27 |

## Body

## Summary

While investigating the existing TODO related to `convert_array_to_matrix`, I found that `_array_diag2contr_diagmatrix` can produce invalid diagonal indices after processing one diagonal pair, leading to a `ValueError` when a remaining diagonal is later applied.

In addition to the reproducible crash, I instrumented the implementation to trace how the tensor dimensions and diagonal indices evolve throughout the conversion. The observations suggest that the remaining diagonal indices are preserved using their original absolute coordinates even after contractions change the tensor dimensionality.

---

## Reproduction

```python
from sympy import Symbol, MatrixSymbol
from sympy.matrices.expressions.special import Identity
from sympy.tensor.array.expressions.array_expressions import (
    _array_tensor_product,
    _array_diagonal,
)
from sympy.tensor.array.expressions.from_array_to_matrix import (
    _array_diag2contr_diagmatrix,
)

k = Symbol("k")

I = Identity(k)
x = MatrixSymbol("x", k, 1)
A = MatrixSymbol("A", k, k)

expr = _array_diagonal(
    _array_tensor_product(I, x, A),
    (1, 2),
    (4, 5),
)

print(_array_diag2contr_diagmatrix(expr))
```

---

## Actual Output

```text
Traceback (most recent call last):
  File "...run_tests.py", line ...
    print(_array_diag2contr_diagmatrix(expr))
  File "...from_array_to_matrix.py", line 716, in _array_diag2contr_diagmatrix
    td = _array_diagonal(tc, *diag_indices_new)
  File "...array_expressions.py", line ...
    raise ValueError("index is larger than expression shape")

ValueError: index is larger than expression shape
```

---

## Expected Behavior

The function should successfully construct the remaining diagonal expression after the contraction, or reject the input earlier if this form is intentionally unsupported.

It should not generate diagonal indices that are outside the bounds of the transformed tensor.

---

## Investigation

To understand the failure, I instrumented `_array_diag2contr_diagmatrix` and traced the following values after every mutation:

* `args`
* `diag_indices`
* `mapping`
* `cumul`
* `cumul_now`
* `contr_indices`

I also printed the tensor immediately before

```python
_array_diagonal(tc, *diag_indices_new)
```

including:

* `get_shape(tc)`
* `get_ndim(tc)`
* `diag_indices_new`

Finally, I manually compared the remaining diagonal indices against the transformed tensor after the contraction.

### Observations

For the reproducer above:

Initial state

```
args:
[I, x, A]

diag_indices:
[(1, 2), (4, 5)]
```

After processing the first diagonal:

```
args:
[I, OneArray(1), A, DiagMatrix(x)]

diag_indices:
[None, (4, 5)]
```

Immediately before constructing the remaining diagonal:

```
get_ndim(tc) = 5

diag_indices_new = [(4, 5)]
```

Since the transformed tensor has only five dimensions, the maximum valid axis is `4`.

The remaining diagonal still references axis `5`, which results in

```
ValueError:
index is larger than expression shape
```

---

## Additional Experiments

I repeated the investigation on multiple inputs.

### Example 1 (crashing reproducer)

```python
_array_diagonal(
    _array_tensor_product(I, x, A),
    (1, 2),
    (4, 5),
)
```

Result:

* crashes with `ValueError`

---

### Example 2 (original `convert_array_to_matrix` example)

```python
_array_diagonal(
    _array_tensor_product(I, x, A, B),
    (1, 2),
    (5, 6),
)
```

This does not crash, but tracing the same internal state showed that the remaining diagonal indices continue to use their original absolute positions after the first contraction.

The resulting expression returned by `convert_array_to_matrix` also matches the TODO currently present in the corresponding test file indicating that the conversion produces an incorrect result.

---

### Example 3

A different tensor configuration where the remaining diagonal lies entirely before the contracted axes did not exhibit this behavior.

This suggests that the issue depends on the relative position of the remaining diagonal with respect to the axes removed by the contraction.

---

## Hypothesis

Based on the instrumentation above, I suspect the remaining entries of `diag_indices` retain their original absolute axis numbers after `_array_diag2contr_diagmatrix` performs a contraction that changes the tensor dimensionality.

If this is the case, the remaining diagonal indices no longer correspond to the transformed tensor, which would explain:

* the reproducible `ValueError` in the minimal example, and
* the incorrect behavior currently noted by the TODO in `test_convert_array_to_matrix.py`.

I have not implemented a fix, but the observations above consistently point toward the remaining diagonal indices no longer matching the transformed tensor after the first contraction.

If this diagnosis is correct, the remaining diagonal indices likely need to be recomputed (or remapped) after contractions modify the tensor structure before `_array_diagonal` is called.

