# 30413: integrate loggamma and polygamma

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30413](https://github.com/sympy/sympy/issues/30413) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-04 |
| **Updated** | 2026-09-06 |

## Body

SymPy:
```python
In [5]: integrate(loggamma(x), x)
Out[5]:
⌠
⎮ loggamma(x) dx
⌡

In [6]: integrate(polygamma(0, x), x)
Out[6]:
⌠
⎮ polygamma(0, x) dx
⌡

In [7]: integrate(polygamma(1, x), x)
Out[7]:
⌠
⎮ polygamma(1, x) dx
⌡

In [8]: integrate(polygamma(2, x), x)
Out[8]:
⌠
⎮ polygamma(2, x) dx
⌡
```

WolframAlpha:

<img width="1040" height="201" alt="Image" src="https://github.com/user-attachments/assets/271d79a2-8da1-4937-9544-6eb03ccfa1ef" />

<img width="1040" height="164" alt="Image" src="https://github.com/user-attachments/assets/077d4ab5-00aa-4737-b85f-32ae4bea7792" />

Rule:

$$
\ln\Gamma(x) = \psi^{(-1)}(x)
$$

$$
\int \psi^{(n)}(x) dx = \psi^{(n-1)}(x)
$$
