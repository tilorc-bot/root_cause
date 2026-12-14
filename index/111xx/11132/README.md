# 11132: tuple and list don't have pretty printed brackets (with ascii pprint)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11132](https://github.com/sympy/sympy/issues/11132) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2016-05-18 |
| **Updated** | 2016-06-03 |

## Body

```
>>> pprint(sympify('(2,3,x/(y+z/exp(2*I)))'))
            x      
(2, 3, -----------)
              -2*I 
       y + z*e     

>>> print(pretty(sympify('[2,3,x/(y+z/exp(2*I))]')))
            x      
[2, 3, -----------]
              -2*I 
       y + z*e     
```

The () and [] for the tuple and list don't pretty print.

