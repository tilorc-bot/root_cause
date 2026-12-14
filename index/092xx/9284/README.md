# 9284: Force implicit summation of Indexed objects to require encapsulation in EinsteinSum function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9284](https://github.com/sympy/sympy/issues/9284) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2015-04-12 |
| **Updated** | 2019-03-22 |

## Body

IMO the automatic summation of repeated indices in expressions involving Indexed objects (from tensor/indexed.py), i.e. the Einstein summation convention, should require some sort of encapsulating object in order to take effect. To be concrete, I imagine something like this:

``` python
from sympy import symbols, IndexedBase, EinsteinSum
A, x = symbols('A x', cls=IndexedBase)
i, j = symbols('i j')
ein_sum = EinsteinSum(A[i, j] * x[j])
```

The advantages would be:
- User has to know they want summation in order to get it.
- Right now Indexed objects are our only way (correct me if I'm wrong!) of supporting multidimensional arrays, so hardcoding in implicit summation seems limiting.
- We could in the future support arbitrary sums (not just of repeated indices) by e.g. passing extra keyword arguments to EinsteinSum. In my research, I've definitely encountered weird expressions involving repeated indices not intended to be summed, or a sum with > 2 repetitions of an index (although this is rare).
- The functions in tensor/indexed_methods.py could simply be methods of the EinsteinSum function, which is cleaner IMO.
- Allows other custom handling, e.g. custom derivatives, custom lambdify(), etc. Right now we rely on detecting if there are any Indexed objects in an expression which is awkward.

Disadvantages:
- Bunch of code to write. (I've already done a lot of it.)
- Breaks existing client code?
- Have to write EinsteinSum each time.

Open questions:
- Name = EinsteinSum? Or something else?

