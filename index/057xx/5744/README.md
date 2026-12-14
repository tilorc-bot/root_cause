# 5744: IPython in SymPy Live?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5744](https://github.com/sympy/sympy/issues/5744) |
| **State** | open |
| **Labels** | `Bug`, `IPython`, `SymPy Live`, `imported` |
| **Opened** | 2011-08-19 |
| **Updated** | 2021-11-19 |

## Body

```
Mateusz, have you ever looked at the possibility of running IPython in SymPy Live?  The plain terminal console is pure Python, so it should work.  We won't be able to use the kernel architecture because it requires zeromq.

Also, in this talk from SciPy ( http://www.archive.org/details/Wednesday-203-10-GoogleAppEngineForPython ), he briefly mentions at the end that you can use IPython to get an interactive session into the development server (maybe that's different), using kay (start at around 19:00).

Anyway, I'm wondering if some of these problems we're having with serialization have not already been solved, and anyway it would make some issues like issue 5688 trivial to fix.
```

Original issue for #5744: http://code.google.com/p/sympy/issues/detail?id=2645
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5688
Original owner: https://code.google.com/u/asmeurer@gmail.com/

