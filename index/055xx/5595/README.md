# 5595: Should mpmath use the polys ground types?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5595](https://github.com/sympy/sympy/issues/5595) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2011-06-16 |
| **Updated** | 2021-11-19 |

## Body

```
Like the polys, if gmpy is installed, mpmath will automatically take advantage of it.  See mpmath/libmp/backend.py

Should we make this respect the polys ground types, so that if the polys are set to use python types manually, so is mpmath?
```

Original issue for #5595: http://code.google.com/p/sympy/issues/detail?id=2496
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

