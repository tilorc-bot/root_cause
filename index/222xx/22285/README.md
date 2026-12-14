# 22285: commutative=False breaks boolean expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22285](https://github.com/sympy/sympy/issues/22285) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2021-10-14 |
| **Updated** | 2021-10-19 |

## Body

I would like to use the commutative=False argument to symbols to make sure
my expressions aren't arbitrarily re-arranged.  But in the case of boolean expressions,
I get some un-anticipated behavior.
```
In [1]: from sympy import *                                                     

In [2]: p,q = symbols('p,q', commutative=True) 
   ...: pprint(p&q) 
   ...: pprint(p|q) 
   ...: p,q = symbols('p,q', commutative=False) 
   ...: pprint(p&q) 
   ...: pprint(p|q)                                                             
p ∧ q
p ∨ q
True
True
```
In the first case, the expressions come out as usual
