# 6436: AssocOp uses _sympify, LatticeOp sympify; sympify booleans

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6436](https://github.com/sympy/sympy/issues/6436) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `logic` |
| **Opened** | 2012-07-28 |
| **Updated** | 2015-04-17 |

## Body

```
LatticeOp sympifies arguments. Is there a particular performance reason why AssocOp is using _sympify instead of sympify?

This is an issue as _sympify runs in strict mode and will throw an error whenever you're trying to sympify a boolean value - which is quite useful in the logic module (Xor is an associative operation).
```

Original issue for #6436: http://code.google.com/p/sympy/issues/detail?id=3337
Original author: https://code.google.com/u/112709045275100456772/

