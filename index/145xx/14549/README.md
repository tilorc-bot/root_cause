# 14549: Definite Integral for Beta Function hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14549](https://github.com/sympy/sympy/issues/14549) |
| **State** | open |
| **Labels** | `integrals.definite` |
| **Opened** | 2018-03-24 |
| **Updated** | 2021-09-08 |

## Body

```
1                                   
⌠                                   
⎮        -p - q ⎛ p - 1    q - 1⎞   
⎮ (x + 1)      ⋅⎝x      + x     ⎠ dx
⌡                                   
0                                   
```
```python
>>> integrate((x**(p-1) + x**(q-1))/(1 + x)**(p+q), (x, 0, 1))
```
The above integral hangs in SymPy.

The answer is `Beta(p, q) = Gamma(p) * Gamma(q) / Gamma(p+q)`
