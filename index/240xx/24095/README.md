# 24095: regression in lambdify: module=['scipy'] ignored for sqrt

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24095](https://github.com/sympy/sympy/issues/24095) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2022-09-28 |
| **Updated** | 2023-12-19 |

## Body

sympy 1.11 has a regression where despite calling lambdify with the module=['scipy'] option, the sqrt function is nonetheless taken from numpy, thus breaking code for complex numbers (sympy <=1.10.x worked just fine in this regard).

Here is a mwe:
***
import sympy as sp
x = sp.symbols('x')
f = sp.lambdify(x,sp.sqrt(x),modules=["scipy"])
f(-2)
\<lambdifygenerated-3\>:2: RuntimeWarning: invalid value encountered in sqrt
  return sqrt(x)
***
The problem is seen here:
***
?f
Signature: f(x)
Docstring:
Created with lambdify. Signature:

func(x)

Expression:

sqrt(x)

Source code:

def _lambdifygenerated(x):
    return sqrt(x)


Imported modules:

from numpy import sqrt
***
Note how sqrt is imported from numpy under  "imported modules" (this was not the case in sympy 1.10).
This should not happen with the modules=["scipy"] option.

Current workaround:
***
import scipy
f = sp.lambdify(x,sp.sqrt(x),modules=["scipy",{'sqrt':scipy.sqrt}])
f(-2)
Out[7]: 1.4142135623730951j
***


