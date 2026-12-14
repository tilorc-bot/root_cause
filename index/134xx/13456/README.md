# 13456: factor for MatrixSymbol, wrong atoms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13456](https://github.com/sympy/sympy/issues/13456) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2017-10-15 |
| **Updated** | 2019-02-28 |

## Body

In polytools.py for `factor(., deep=True)` is
```python
muladd = f.atoms(Mul, Add)
```
which is not work fine for MatrixSymbol, because MatrixSymbol use `MatMul` and `MatAdd`.
