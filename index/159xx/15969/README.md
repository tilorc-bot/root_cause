# 15969: ratsimp does not work when these is a root in the numerator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15969](https://github.com/sympy/sympy/issues/15969) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-02-12 |
| **Updated** | 2019-02-26 |

## Body

```
from sympy import *
ratsimp(sqrt(15)/180 + S(1)/18)       
```               
gives                   
`Out[10]: sqrt(15)/180 + 1/18`
not
`(sqrt(15)+10)/180`

sympy master branch at c267d554e16f0392af2b22a2922cbe0db7e8c798


