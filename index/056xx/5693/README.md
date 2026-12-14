# 5693: Better handling of multi-line statements at SymPy Live

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5693](https://github.com/sympy/sympy/issues/5693) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported` |
| **Opened** | 2011-07-23 |
| **Updated** | 2021-11-19 |

## Body

```
If you enter "def f(x):" at SymPy Live and click "Evaluate", you get a SyntaxError: unexpected EOF while parsing.

I don't think it's clear to a new user that you have to put a function definition all on one line (though I can't say for sure what is and what isn't clear to a new user).  In Python and IPython, entering something like this automatically asks for new stuff. Perhaps we should do the same.  I'm not sure what the best solution here is, actually.  Should we make Shift-Enter and Enter act the same (create a newline) when the previous line ends in ":"?  Should we "evaluate" it, but still allow further indented stuff to be queued in (this would be harder to do architecturally)?  Or should we leave it as it is, but make it clearer that you can evaluate multiple lines at once?
```

Original issue for #5693: http://code.google.com/p/sympy/issues/detail?id=2594
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

