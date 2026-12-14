# 28200: Constructing modulus of summation takes forever! and very large recursive stack!

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28200](https://github.com/sympy/sympy/issues/28200) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-07-01 |
| **Updated** | 2025-07-01 |

## Body

repo
```
import sympy as sp
import sys

# Increase recursion limit
sys.setrecursionlimit(10000000)
# Create symbols
a = sp.symbols('a1:200')
expression = sum(a)
b = expression*192 % 213
```
