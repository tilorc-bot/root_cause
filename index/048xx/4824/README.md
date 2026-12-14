# 4824: Implement switch manager for expand() and possibly others

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4824](https://github.com/sympy/sympy/issues/4824) |
| **State** | open |
| **Labels** | `Bug`, `imported` |
| **Opened** | 2009-11-28 |
| **Updated** | 2021-11-19 |

## Body

```
See this thread: http://groups.google.com/group/sympy/browse_thread/thread/ece2c293ca85f351/199c3ddb9bbf faa3?lnk=gst&q=expand+smichr#199c3ddb9bbffaa3

Here is an excerpt to get the idea:
"""
The idea is this (using expand as an 
example): 
expr.expand() uses all default expansion methods 
expr.expand(log=False) uses all default expansions EXCEPT log (can 
also use log=0 instead of log=False) 
expr.expand(log=True) uses ONLY the log expansion (can also use log=1 
instead of log=True) 
expr.expand(mul=True,multinomial=True) uses ONLY the mul and 
multinomial expansion 
"""

There is some sample code if you follow the link above.
```

Original issue for #4824: http://code.google.com/p/sympy/issues/detail?id=1725
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #4930, #5035
Original owner: https://code.google.com/u/117933771799683895267/

