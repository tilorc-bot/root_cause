# 30917: do we need more careful gatekeepers for objects entering with `is_symbol`?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30917](https://github.com/sympy/sympy/issues/30917) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2026-11-01 |
| **Updated** | 2026-12-09 |

## Body

After looking at #30910 and reviewing #30858 I see that allowing `is_symbol` or `_diff_wrt` items into objects can create a lot of questions. I wonder if the gates that allow them in should maybe be protected a little more if they don't have meaning in that context (like Lambda or Derivatives). Here are some questions I had just trying to understand what should or should not be allowed in a Lambda having some type of Indexed object:

Given
```python
x=IndexedBase('x')
y=IndexedBase('y')
s = Symbol('s')
i, j = var('i,j')
```
Do these have meaning?
```python
Lambda(x, x + 1)
Lambda(x[i], x[i] + s)
```
Can you replace `x` with `x[i], x[j], y, s`?
Can you replace `x[i]` with `x, x[j], y, s`?
Can you replace `s` with `x, x[i], y, y[j]`?

Here is a summary of objects currently in SymPy that are related to symbols. I used ChatGPT iteratively to produce this.

------
🤖

## Symbol-like objects in SymPy

The examples use `i`, `j`, and `n` as integer symbols, with:

```python
A = IndexedBase('a', shape=(n, 4)) (shape can be None, too)
M = MatrixSymbol('M', n, 4)
T = ArraySymbol(t, (n, 4))
```

| Class | Example | `is_symbol` | `is_Symbol` | `is_Atom` | `thing.args` | `_diff_wrt` | `free_symbols` | `n`: in / has_free |
|---|---|---|---|---|---|---|---|---|
| `Symbol` | `x` | True | True | True | `()` | True | `{x}` | No / No |
| `Dummy` | `_x` | True | True | True | `()` | True | `{_x}` | No / No |
| `Wild` | `w_` | True | True | True | `()` | True | `{w_}` | No / No |
| `CoordinateSymbol` | `C_0` | False | False | False | `(C, 0)` | False | `{}` | No / No |
| `CoordinateSym` | `Q_x` | True | True | True | `()` | True | `{Q_x}` | No / No |
| `DeferredVector` | `d` | True | True | True | `()` | True | `{d}` | No / No |
| `Pauli` | `sigma1` | True | True | True | `()` | True | `{sigma1}` | No / No |
| `Object` | `Object("o")` | True | True | True | `()` | True | `{Object("o")}` | No / No |
| `Indexed` | `a[i,j]` | True | False | True | `(a, i, j)` | True | `{a[i,j], a, n, i, j}` | Yes / Yes |
| `IndexedBase` | `a` | True | False | True | `(a, (n,4))` | False | `{a, n}` | Yes / Yes |
| `Idx` | `k` | True | False | True | `(k, (0,n-1))` | True | `{k}` | No / Yes |
| `MatrixElement` | `M[i,j]` | True | False | False | `(M, i, j)` | True | `{M, i, j}` | No / Yes |
| `MatrixSymbol` | `M` | True | False | False | `(M, n, 4)` | True | `{M}` | No / Yes |
| `ArrayElement` | `t[i,j]` | True | False | False | `(t, (i,j))` | True | `{t, n, i, j}` | Yes / Yes |
| `ArraySymbol` | `t` | False | False | False | `(t, (n,4))` | False | `{t, n}` | Yes / Yes |
| `BaseScalar` | `N.x` | True | False | True | `(0, N)` | True | `{N.x}` | No / No |
| `RandomSymbol` | `R` | True | False | True | `(R, P_R)` | True | `{R}` | No / No |
| `RandomIndexedSymbol` | `B[i]` | True | False | True | `(B[i], PSpace())` | True | `{B[i], i}` | No / No |
| `RandomMatrixSymbol` | `Z` | True | False | True | `(Z, n, 4, PSpace())` | True | `{Z}` | No / Yes |
| `JointRandomSymbol` | `J` | True | False | True | `(J, PSpace())` | True | `{J}` | No / No |

`P_R` abbreviates the normal random variable's probability space, `SingleContinuousPSpace(R, NormalDistribution(0, 1))`. The random-object arguments use underlying labels, which may print identically to the random objects themselves.

## What stands out

### 1. `is_Atom=True` doesn't imply `args == ()`

For example:

```python
>>> A[i, j].is_Atom, A[i, j].args
(True, (a, i, j))

>>> A.is_Atom, A.args
(True, (a, (n, 4)))
```

The closely corresponding matrix objects behave differently:

```python
>>> M[i, j].is_Atom, M[i, j].args
(False, (M, i, j))
```

This means `is_Atom` cannot be used as a reliable indication that an expression has no arguments or internal structure.

### 2. `has_free(n)` versus membership in `free_symbols`

There are cases where a symbol is structurally accessible but not reported in `free_symbols`:

```python
>>> n in M.free_symbols, M.has_free(n)
(False, True)

>>> n in k.free_symbols, k.has_free(n)
(False, True)
```

In both cases, `n` is part of the object's structural representation, but it is not included among the free symbols.

On the other hand, the following condition held for all examples tested:

```python
all(thing.has_free(s) for s in thing.free_symbols)
```

### 3. `_diff_wrt` is not equivalent to `is_symbol`

The three indexed families follow different conventions:

```python
>>> A.is_symbol, A._diff_wrt
(True, False)

>>> M.is_symbol, M._diff_wrt
(True, True)

>>> T.is_symbol, T._diff_wrt
(False, False)

>>> T[i, j].is_symbol, T[i, j]._diff_wrt
(True, True)
```

This distinction matters when determining which symbol-like objects can be used as differentiation variables.

### 4. Symbolic containers and their elements behave inconsistently

`IndexedBase`, `MatrixSymbol`, and `ArraySymbol` represent similar concepts but differ in their symbolic properties.

- `IndexedBase` has `is_symbol=True`, `is_Atom=True`, and `_diff_wrt=False`.
- `MatrixSymbol` has `is_symbol=True`, `is_Atom=False`, and `_diff_wrt=True`.
- `ArraySymbol` has `is_symbol=False`, `is_Atom=False`, and `_diff_wrt=False`.

Their corresponding indexed elements also differ:

- `Indexed` includes itself in `free_symbols` and has `is_Atom=True`.
- `MatrixElement` includes its parent in `free_symbols` and has `is_Atom=False`.
- `ArrayElement` includes its underlying name and shape symbols in `free_symbols` and has `is_Atom=False`.

## Conclusion

The table exposes several different interpretations of symbolic identity in SymPy.

In particular, `is_symbol`, `is_Symbol`, `is_Atom`, `_diff_wrt`, and membership in `free_symbols` are not interchangeable.

The most significant inconsistencies appear among the indexed, matrix, and array families, where objects representing closely related concepts have different behavior with respect to atomicity, differentiation, and free-symbol discovery.

