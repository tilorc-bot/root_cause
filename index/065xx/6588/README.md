# 6588: Docstring formatting for section titles

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6588](https://github.com/sympy/sympy/issues/6588) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `Easy to Fix`, `imported` |
| **Opened** | 2012-11-01 |
| **Updated** | 2026-11-26 |

## Body

```
Every occurrence of a section title inside a docstring should be followed by an empty line. This is to ensures that it looks good in html and pdf. A properly formatted section looks like this:

        Examples
        ========

        >>> from sympy import symbols, pi, exp
        >>> x, y, z = symbols('x y z')
        >>> (1 + x*y).xreplace({x: pi})
        pi*y + 1
```

Original issue for #6588: http://code.google.com/p/sympy/issues/detail?id=3489
Original author: https://code.google.com/u/102137482174297837682/

