# 30260: integrate x/sin(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30260](https://github.com/sympy/sympy/issues/30260) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-13 |
| **Updated** | 2026-12-09 |

## Body

SymPy:
```python
In [1]: integrate(x/sin(x), x)
Out[1]:
⌠
⎮   x
⎮ ────── dx
⎮ sin(x)
⌡
```

WolframAlpha:

<img width="1040" height="206" alt="Image" src="https://github.com/user-attachments/assets/eb3dded0-cbe2-4863-a84d-7c5749ec7b17" />

Steps to solve this integral involve tricky u-substitution and the dilog integral rule.
