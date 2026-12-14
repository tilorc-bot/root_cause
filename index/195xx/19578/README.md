# 19578: make ConditionSet signature like Lamda

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19578](https://github.com/sympy/sympy/issues/19578) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2020-06-17 |
| **Updated** | 2020-06-19 |

## Body

from #19512 comment by @oscarbenjamin 
```
Maybe [ConditionSet] should do the same as Lambda and convert a single symbol to a 1-tuple:

In [25]: Lambda(x, y).signature                                                                                                                
Out[25]: (x,)

In [26]: Lambda((x,), y).signature                                                                                                             
Out[26]: (x,)

In [27]: Lambda((x, y), y).signature                                                                                                           
Out[27]: (x, y)
```
Note that ConditionSet does not have a `signature` attribute: it uses `sym`:

```
>>> ConditionSet(x,x>0,Integers).sym
x
>>> ConditionSet((x,y),x>0,Integers**2).sym
(x, y)
```
