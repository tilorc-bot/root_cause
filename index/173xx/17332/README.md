# 17332: Matrix singular values should be exactly real numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17332](https://github.com/sympy/sympy/issues/17332) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-08-02 |
| **Updated** | 2020-09-01 |

## Body

The singular values of a complex matrix are always real. Therefore I would not expect a small imaginary part to be returned in any case. However it does happen with the following example:

```python
from sympy import Matrix, N

m = Matrix(
    [
        [1.04880884817015, 0, 0, 0],
        [0.953462589245592, 0.436931448752652, 0, 0],
        [0.953462589245592, 0.20806259464412, 0.384212242932273, 0],
        [0.953462589245592, 0.20806259464412, 0.123939433203959, 0.36367301868042],
    ]
)

print(list(map(N, m.singular_values())))
```

Where the output is:

```
[2.02484567313166 + 0.e-48*I, 0.316227766016839 + 0.e-47*I, 0.316227766016838 - 0.e-47*I, 0.316227766016837 - 0.e-47*I]
```

I have tried this with sympy 1.4.
