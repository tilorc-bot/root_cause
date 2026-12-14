# 14137: 1/2 + Sum(cos(k*t), (k, 1, n)) cannot be calculated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14137](https://github.com/sympy/sympy/issues/14137) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-09 |
| **Updated** | 2019-02-26 |

## Body

I have seen this evaluation used in the theory of Fourier series

The sum is
```
n + 1/2                             if t/2*pi is an integer
sin((n + 1/2)*t)/(2*sin(t/2))       otherwise
```
