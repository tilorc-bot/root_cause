# 11114: consider the cost of type checking for time critical functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11114](https://github.com/sympy/sympy/issues/11114) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2016-05-15 |
| **Updated** | 2019-03-17 |

## Body

`igcd` converts its arguments to integers and whether or not the input is an int (or Integer) has a big impact on speed; even the function call to do the test has a large impact. Consider the following:

``` python
>>> from sympy.core.numbers import _gcdcache as G
>>> from fractions import gcd
>>> def Go(args, gcd):
...  for i in range(len(args)):
...   for j in range(i):
...    gcd(args[i],args[j])
...
>>> G.clear()  # start with no cached values
>>> t=time();Go(list(Range(100)), igcd);time()-t
0.09799981117248535

Now run again taking advantage of the values that have all
been cached:

>>> t=time();Go(list(Range(100)), igcd);time()-t
0.06399989128112793

Now send ints instead of Integers:

>>> t=time();Go(list(range(100)), igcd);time()-t
0.03299999237060547

Now avoid the cache and type checking altogether by using `gcd` from `fractions`:

>>> t=time();Go(range(100), gcd);time()-t
0.012000083923339844

And try to do so with Integers and the run time goes back up (I assume) because there is type-checking in the `Integer.__mod__` function.

>>> t=time();Go(list(Range(100)), gcd);time()-t
0.10300016403198242
```

The take-away is that arg type matters and we need to think about at what level to stop checking argument types. There is an order of magnitude difference (factor of 10) in avoiding the type-checking and working with ints. So when computing the gcd of values is a critical parrt of some routine, it might be better (for internal code) to not use a function like `igcd` and to make sure that the arguments are converted to `int` before processing them with something like `gcd` or `reduce(gcd, args, 0)` (to handle many args efficiently).

