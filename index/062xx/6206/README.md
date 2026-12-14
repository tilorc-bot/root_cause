# 6206: docscrape.py extension only allows a set number of headers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6206](https://github.com/sympy/sympy/issues/6206) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `imported` |
| **Opened** | 2012-02-27 |
| **Updated** | 2021-11-19 |

## Body

```
From doc/ext/docscrape.py:

self._parsed_data = {
    'Signature': '',
    'Summary': [''],
    'Extended Summary': [],
    'Parameters': [],
    'Returns': [],
    'Raises': [],
    'Warns': [],
    'Other Parameters': [],
    'Attributes': [],
    'Methods': [],
    'See Also': [],
    'Notes': [],
    'Warnings': [],
    'References': '',
    'Examples': '',
    'index': {}
    }

Only these header names can be used as underlined headers in docstrings.  But we should allow arbitrary headers.  This would allow us to organize long docstrings better (c.f. the simplify() docstring).

See the discussion at https://github.com/sympy/sympy/pull/1030#r415781 .
```

Original issue for #6206: http://code.google.com/p/sympy/issues/detail?id=3107
Original author: https://code.google.com/u/asmeurer@gmail.com/

