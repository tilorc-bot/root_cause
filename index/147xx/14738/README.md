# 14738: dup_count_complex_roots() can't handle degenerate cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14738](https://github.com/sympy/sympy/issues/14738) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-05-23 |
| **Updated** | 2024-07-24 |

## Body

At least, if length of the real interval for the initial rectangle is zero:
```
In [4]: dup_count_complex_roots([1, 0, 1], ZZ, inf=(ZZ(0),ZZ(-1)), sup=(ZZ(0), ZZ(2)))
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
<ipython-input-4-ea013456e06e> in <module>()
----> 1 dup_count_complex_roots([1, 0, 1], ZZ, inf=(ZZ(0),ZZ(-1)), sup=(ZZ(0), ZZ(2)))

~/src/sympy/sympy/polys/rootisolation.py in dup_count_complex_roots(f, K, inf, sup, exclude)
   1266     Q_L4 = _intervals_to_quadrants(I_L4, f1L4F, f2L4F, t, v, F)
   1267 
-> 1268     T = _traverse_quadrants(Q_L1, Q_L2, Q_L3, Q_L4, exclude=exclude)
   1269 
   1270     return _winding_number(T, F)

~/src/sympy/sympy/polys/rootisolation.py in _traverse_quadrants(Q_L1, Q_L2, Q_L3, Q_L4, exclude)
   1160                 rules.append((_rules_ambiguous[qq], corners[(j, i)]))
   1161             else:
-> 1162                 raise NotImplementedError("3 element rule (corner): " + str(qq))
   1163 
   1164         q1, k = Q[0], 1

NotImplementedError: 3 element rule (corner): ('OO', 'OO', 'A1')
```

The output should be 2, I think.  Consider
```
In [6]: dup_count_complex_roots([1, 0, 1], ZZ, inf=(ZZ(0),ZZ(-1)), sup=(QQ(1, 100000), ZZ(2)))
Out[6]: 2
```
