# 30297: floor of log evalf fails when chop=True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30297](https://github.com/sympy/sympy/issues/30297) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-18 |
| **Updated** | 2026-08-20 |

## Body

Python 3.14.7
Sympy 1.14

**Reproduce** 

```
 from sympy import (
      Integer,
      floor,
      log,
  )
  from sympy.abc import x
  
  exprtest = floor(log(x, 2))
  
  result = exprtest.evalf(chop=True, subs={x: Integer(2)})

```
**Error**
ValueError: could not convert prec to positive int


