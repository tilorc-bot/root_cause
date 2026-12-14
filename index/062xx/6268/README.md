# 6268: qapply fully expands arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6268](https://github.com/sympy/sympy/issues/6268) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `physics.quantum` |
| **Opened** | 2012-03-20 |
| **Updated** | 2025-01-27 |

## Body


Currently in physics.quantum we have behavior like the following

```
In [1]: qapply((x+y)*Ket())
Out[1]: x⋅❘ψ⟩ + y⋅❘ψ⟩
```

Ideally qapply wouldn't expand the scalar add (x+y). I.e. we want

`Out[1]: (x+y)⋅❘ψ⟩`

Previous conversation was on pull 1137 https://github.com/sympy/sympy/pull/1137

Original issue for #6268: http://code.google.com/p/sympy/issues/detail?id=3169
Original author: https://code.google.com/u/109882876523836932473/

