# 30401: missing solution set: `solveset(sin(4*x) + sin(3*x), x, S.Reals)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30401](https://github.com/sympy/sympy/issues/30401) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-03 |
| **Updated** | 2026-09-07 |

## Body

sympy commit hash: 48b80f446e32c88b60a79f0fce01b90e9cdd5703
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

```python
solveset(sin(4*x) + sin(3*x), x, S.Reals)
```

returns

```python
{2nπ | n∈Z}
∪ {2nπ+2atan(CRootOf(x^6 - 21x^4 + 35x^2 - 7,3)) | n∈Z}
∪ {2nπ+2atan(CRootOf(x^6 - 21x^4 + 35x^2 - 7,4)) | n∈Z}
∪ {2nπ+2atan(CRootOf(x^6 - 21x^4 + 35x^2 - 7,5)) | n∈Z}
∪ {2nπ+2atan(CRootOf(x^6 - 21x^4 + 35x^2 - 7,0))+2π | n∈Z}
∪ {2nπ+2atan(CRootOf(x^6 - 21x^4 + 35x^2 - 7,1))+2π | n∈Z}
∪ {2nπ+2atan(CRootOf(x^6 - 21x^4 + 35x^2 - 7,2))+2π | n∈Z}
```

the output is equivalent to:

```math
\left\{\frac{2k\pi}{7} | k\in\mathbb Z\right\}
```
which is mathematically wrong.

Although `{π⋅(2⋅n + 1) │ n ∊ ℤ}` is a subset of the mathematically correct solution set, it is missing from the output.

Other comments:

```math
\sin(4x)+\sin(3x)=2\sin\left(\frac{7x}{2}\right)\cos\left(\frac{x}{2}\right)
```

```python
In [1]: simplify(sin(4*x) + sin(3*x) -2*sin(7*x/2)*cos(x/2))
Out[1]: 0

In [2]: (sin(4*x) + sin(3*x)).subs(x, pi)
Out[2]: 0
```

