# 10301: Union of Universal Set complements

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10301](https://github.com/sympy/sympy/issues/10301) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2015-12-22 |
| **Updated** | 2015-12-26 |

## Body

```
In [ ]: Union(Complement(Interval(0, 5), Interval(0,1)), Complement(Interval(0,5), Interval(2,3)))
Out[ ]: [0, 5]
In [ ]: a = Complement(S.UniversalSet, Interval(0,1))
In [ ]: b = Complement(S.UniversalSet, Interval(2,3))
In [ ]: Union(a, b) 
Out[ ]: (UniversalSet() \ [0, 1]) ∪ (UniversalSet() \ [2, 3])
```

EDIT:
Shouldn't the `Union` in the above case give `UniversalSet()` as the output ?

