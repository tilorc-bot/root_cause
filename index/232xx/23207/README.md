# 23207: `solve` and `solveset` return additional nonsensical solutions for exponential equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23207](https://github.com/sympy/sympy/issues/23207) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2022-03-04 |
| **Updated** | 2022-03-09 |

## Body

sympy seems to struggle to solve exponential equations when the variable being solved for is in the exponent of `e`.

```python
sx = Symbol("x")
eq = Eq(0.99, 1 - exp(-2.3 * sx))
solve(eq, sx)
```
Returns
```
[2.00224790695134,
 2.00224790695134 - 16.3909181926424*I,
 2.00224790695134 - 10.9272787950949*I,
 2.00224790695134 + 10.9272787950949*I,
 2.00224790695134 + 16.3909181926424*I,
 2.00224790695134 - 30.0500166865111*I,
 2.00224790695134 - 21.8545575901899*I,
 2.00224790695134 + 21.8545575901899*I,
 2.00224790695134 + 30.0500166865111*I,
 2.00224790695134 - 27.3181969877373*I,
 2.00224790695134 - 24.5863772889636*I,
 2.00224790695134 - 19.1227378914161*I,
 2.00224790695134 - 13.6590984938687*I,
 2.00224790695134 - 8.1954590963212*I,
 2.00224790695134 - 2.73181969877373*I,
 2.00224790695134 + 2.73181969877373*I,
 2.00224790695134 + 8.1954590963212*I,
 2.00224790695134 + 13.6590984938687*I,
 2.00224790695134 + 19.1227378914161*I,
 2.00224790695134 + 24.5863772889636*I,
 2.00224790695134 + 27.3181969877373*I,
 2.00224790695134 - 5.46363939754747*I,
 2.00224790695134 + 5.46363939754747*I]
```
The first solution is correct, but the rest of the solutions do not make any sense.

```python
solveset(eq, sx)
```
Returns
```
ImageSet(Lambda(_n, 0.869565217391304*_n*I*pi + 2.00224790695134), Integers)
```
Which appears to be the same solutions as `solve`, but still nonsensical.
