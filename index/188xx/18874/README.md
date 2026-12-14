# 18874: Zero divisor from sring over QQ<sqrt(2) + sqrt(5)>

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18874](https://github.com/sympy/sympy/issues/18874) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-03-15 |
| **Updated** | 2020-03-16 |

## Body

This example seems to work okay:
```julia
In [3]: sring([sqrt(5), sqrt(2), 1, 0], extension=True)                                                                                        
Out[3]: 
(Polynomial ring in  over QQ<sqrt(2) + sqrt(5)> with lex order,
 [-ANP([mpq(-1,6), mpq(0,1), mpq(17,6), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-14,1), mpq(0,1), mpq(9,1)], QQ),
  ANP([mpq(1,6), mpq(0,1), mpq(-11,6), mpq(0,1)], [mpq(1,1), mpq(0,1), mpq(-14,1), mpq(0,1), mpq(9,1)], QQ),
  ANP([mpq(1,1)], [mpq(1,1), mpq(0,1), mpq(-14,1), mpq(0,1), mpq(9,1)], QQ),
  ANP([], [mpq(1,1), mpq(0,1), mpq(-14,1), mpq(0,1), mpq(9,1)], QQ)])
```
However if I have `sqrt(5)+sqrt(2)` as the first expr then I get an error from zero divisors:
```julia
In [4]: sring([sqrt(2)+sqrt(5), sqrt(2), 1, 0], extension=True)                                                                                
...
NotInvertible: zero divisor
```
Should this be expected to work?
