# 26787: Poly.count_roots wrong for algebraic fields because is_negative is wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26787](https://github.com/sympy/sympy/issues/26787) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2024-07-10 |
| **Updated** | 2024-07-15 |

## Body

These should both give True:
```python
In [8]: K = QQ.algebraic_field(sqrt(2))

In [9]: a = K.from_sympy(1 - sqrt(2))

In [10]: K.is_negative(a)
Out[10]: True

In [11]: a = K.from_sympy(sqrt(2) - 2)

In [12]: K.is_negative(a)
Out[12]: False
```
The problem is it only looks at the leading coefficient:
https://github.com/sympy/sympy/blob/3a812204052176854bdfc1ea9d12097c3f9307ca/sympy/polys/domains/algebraicfield.py#L409-L411

That is reasonable when trying to canonicalise signs but not for determining if a real number is actually negative. This then causes the following to fail:
https://github.com/sympy/sympy/blob/3a812204052176854bdfc1ea9d12097c3f9307ca/sympy/polys/densetools.py#L1190-L1213
In turn this is responsible for:
```python
In [1]: p = Poly(x**2 + 2*sqrt(2)*x + 1, extension=True)

In [2]: p.nroots()
Out[2]: [-2.4142135623731, -0.414213562373095]

In [3]: p.count_roots()
Out[3]: 2

In [4]: p.count_roots(-10, 10) # wrong
Out[4]: 0
```
