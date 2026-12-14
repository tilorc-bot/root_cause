# 6448: gremlin in master

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6448](https://github.com/sympy/sympy/issues/6448) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2012-08-04 |
| **Updated** | 2021-11-19 |

## Body

Occasionally a gremlin ([?1034h) is printed during tests of ask.py and ipython.py doctests: 
```
sympy/assumptions/ask.py[2] [?1034h..                                              [OK]
sympy/interactive/tests/test_ipython.py[1] [?1034h.                                [OK]

Details:

executable:         /sw/bin//python2.7  (2.7.3-final-0)
architecture:       64-bit
cache:              yes
ground types:       python
hash randomization: on (PYTHONHASHSEED=3549590290)
```

Original issue for #6448: http://code.google.com/p/sympy/issues/detail?id=3349
Original author: https://code.google.com/u/117933771799683895267/

