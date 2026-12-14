# 21945: Definite integrals with DiracDelta at the boundary

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21945](https://github.com/sympy/sympy/issues/21945) |
| **State** | open |
| **Labels** | `functions`, `printing` |
| **Opened** | 2021-08-25 |
| **Updated** | 2021-09-21 |

## Body

In SymPy 1.8 we have:
```python
In [1]: Heaviside(x)
Out[1]: θ(x)

In [2]: str(Heaviside(x))
Out[2]: 'Heaviside(x)'

In [3]: repr(Heaviside(x))
Out[3]: 'Heaviside(x)'
```
However master gives:
```python
In [1]: Heaviside(x)
Out[1]: θ(x)

In [2]: str(Heaviside(x))
Out[2]: 'Heaviside(x, 1/2)'

In [3]: repr(Heaviside(x))
Out[3]: 'Heaviside(x, 1/2)'
```
I expect this comes from #21452

@hanspi42 was this change to printing intentional?

Would it be better to suppress printing the `1/2` as it is the default?
