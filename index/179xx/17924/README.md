# 17924: solvers: early return in an enumerate over inputs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17924](https://github.com/sympy/sympy/issues/17924) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-11-19 |
| **Updated** | 2019-11-19 |

## Body

While looking at !17723 and related bugs, I noticed this bit of code:
```python
    # preprocess equation(s)
    ###########################################################################
    for i, fi in enumerate(f):
        if isinstance(fi, (Equality, Unequality)):
# ---- 8< ----
                    elif R.is_Symbol:
                        return L
                    elif R.is_Boolean and (~R).is_Symbol:
                        return ~L
                    else:
```
This is from 15bbcab13e81f43b1bafd118be168bd062806f7e couple years ago.

@smichr do those returns look right?  It feels weird to be returning something during an enumerate over inputs...  For example:
```
>>> solve([Eq(x, 10), Eq(y,True), Eq(z,False)])                                                                                                                                 
True
>>> solve([Eq(x, 10), Eq(z,False), Eq(y,True)])                                                                                                                                 
False
```
Maybe they should be assignments to `fi` of some sort instead of returns?

@czgdp1807 was also interested in this code recently.
