# 22654: Printer support for "all" classes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22654](https://github.com/sympy/sympy/issues/22654) |
| **State** | open |
| **Labels** | `printing`, `printing.latex`, `printing.pretty` |
| **Opened** | 2021-12-12 |
| **Updated** | 2021-12-20 |

## Body

To get some impression of which SymPy classes that are (well) printable, I added the following lines to `_test_args`, which is executed on "all" classes:
```
    print("\nsrepr: ", srepr(obj))
    print("str:   ", str(obj))
    print("latex: ", latex(obj))
    print("pretty:")
    print(pretty(obj))
```

The (rather long) result is here (updated from the original issue):

[printingnew.txt](https://github.com/sympy/sympy/files/7743752/printingnew.txt)

Now, when I redirected to a file, it seems like the ASCII-printer was used, so some additional errors because of that.

I'll try to add specific issues identified in this thread, but it can be worth checking if one is up for improving the printer functionality.
