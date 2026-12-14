# 8767: == comparison returns True, but hashes differ

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8767](https://github.com/sympy/sympy/issues/8767) |
| **State** | open |
| **Labels** | `core.cache` |
| **Opened** | 2015-01-07 |
| **Updated** | 2015-01-07 |

## Body

All is good with caching on:

```
certik@redhawk:~/repos/sympy((7d7eb67...))$ bin/isympy 
IPython console for SymPy 0.7.6-git (Python 2.7.6-64-bit) (ground types: python)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at http://docs.sympy.org/dev

In [1]: Function("f")(x).func == Function("f")(y).func
Out[1]: True

In [2]: hash(Function("f")(x).func)
Out[2]: 3750714

In [3]: hash(Function("f")(y).func)
Out[3]: 3750714

In [4]: 
Do you really want to exit ([y]/n)? 
Exiting ...
```

But when we disable cache:

```
certik@redhawk:~/repos/sympy((7d7eb67...))$ bin/isympy -C
IPython console for SymPy 0.7.6-git (Python 2.7.6-64-bit) (ground types: python, cache: off)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at http://docs.sympy.org/dev

In [1]: Function("f")(x).func == Function("f")(y).func
Out[1]: True

In [2]: hash(Function("f")(x).func)
Out[2]: 4339275

In [3]: hash(Function("f")(y).func)
Out[3]: 4340018
```

Now the hashes are different, so also [1] must return False (that _is_ the definition of a hash).

Another bug is that we never want a behavior change when caching is enabled.

@pbrady and I found this together.

