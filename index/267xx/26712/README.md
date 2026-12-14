# 26712: Add a factors function to get factors without multiplicity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26712](https://github.com/sympy/sympy/issues/26712) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2024-06-16 |
| **Updated** | 2024-10-08 |

## Body

This is a trivial function in terms of existing functions but I often find myself wanting this when using SymPy interactively or otherwise:
```python
In [1]: def factors(*args, **kwargs):
   ...:     return [f for f, m in factor_list(*args, **kwargs)[1]]
   ...: 

In [2]: factors((x - 1)**2*(x-2))
Out[2]: [x - 2, x - 1]

In [7]: factors(x*y - y, x)
Out[7]: [x - 1]

In [8]: factors(x*y - y, y)
Out[8]: [y]
```
Although this is trivial it is awkward because there is no way to write the list comprehension inline.

What do people think about adding this?

If added then it should be a method on at least `Poly` and `PolyElement` as well if not something that also appears throughout the `dup_*` etc stack.

Internally factorisation routines actually compute the equivalent of `factors` first before computing the multiplicity afterwards:
https://github.com/sympy/sympy/blob/8255cf243fbaf5142a44f93ad6a5bff62b4de6cf/sympy/polys/factortools.py#L88-L91
