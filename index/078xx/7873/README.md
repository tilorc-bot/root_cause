# 7873: Decorated with @cacheit functions - not tested in py2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7873](https://github.com/sympy/sympy/issues/7873) |
| **State** | open |
| **Labels** | `Documentation`, `Testing`, `core.cache` |
| **Opened** | 2014-08-15 |
| **Updated** | 2016-07-14 |

## Body

and example:

```
$ python2 ./bin/doctest ./sympy/concrete/delta.py
============================= test process starts ==============================
executable:         /usr/bin/python2  (2.7.3-final-0) [CPython]
architecture:       32-bit
cache:              yes
ground types:       gmpy 1.15
hash randomization: on (PYTHONHASHSEED=708458874)


================== tests finished: 0 passed, in 0.04 seconds ===================
$ python3 ./bin/doctest ./sympy/concrete/delta.py
============================= test process starts ==============================
executable:         /usr/bin/python3  (3.2.3-final-0) [CPython]
architecture:       32-bit
cache:              yes
ground types:       python 
hash randomization: on (PYTHONHASHSEED=3333355418)

sympy/concrete/delta.py[2] ..                                               [OK]

================== tests finished: 2 passed, in 5.05 seconds ===================
```

