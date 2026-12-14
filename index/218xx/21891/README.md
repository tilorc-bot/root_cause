# 21891: Using diff on a linear expression expressed through Sum gives another sum instead of constant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21891](https://github.com/sympy/sympy/issues/21891) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2021-08-18 |
| **Updated** | 2021-08-18 |

## Body

I seem to either have found a bug with the differentiation of Sum expressions or I am misunderstanding the use of diff:

```python
import sympy
c_i, x_i, i, n = sympy.symbols('c_i, x_i, i, n')
mysum = sympy.Sum(c_i * x_i, (i, 1, n))
print(mysum.diff(x_i))
```
Result:
`Sum(c_i, (i, 1, n))`

Expected: 
`c_i`

The same happens if I explicitly specify the index as such:
```python
c = sympy.IndexedBase('c')
x = sympy.IndexedBase('x')
i = sympy.symbols("i", cls=sympy.Idx)
mysum = sympy.Sum(c[i] * x[i],[i, 1, n])
print(mysum.diff(x[i]))
```
Result:
Sum(c[i], (i, 1, n))

Expected:
c[i]
