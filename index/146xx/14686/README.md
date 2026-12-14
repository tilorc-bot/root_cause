# 14686: Support autograd's numpy in lambdify?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14686](https://github.com/sympy/sympy/issues/14686) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2018-05-02 |
| **Updated** | 2019-02-10 |

## Body

I am generating some numpy code with ``sympy.lambdify``, which I want to be able to be able to use with [autograd](https://github.com/HIPS/autograd).

autograd, however, requires it's own wrapped version of numpy to work:

```
from sympy import Symbol, Matrix, lambdify
from autograd import jacobian

x = Symbol('x')
f = Matrix([x, x**2])  # Vector function whose jacobian matrix we want to compute
f_lmbda = lambdify(x, f, modules="numpy")
f_jac = jacobian(f_lmbda)
```
Calling e.g. ``f_jac(1.)`` produces

```
.../lib/python3.6/site-packages/autograd/tracer.py:14: UserWarning: Output seems independent of input.
  warnings.warn("Output seems independent of input.")
Out[141]: 
array([[ 0.],
       [ 0.]])
```

Which is due to ``lambdify`` using ``numpy`` rather than ``autograd.numpy``.

I have produced a minimal hack to allow specifying ``modules=autograd.numpy`` in the lambdify function by modifying ``sympy.lambdify.py`` with

```
MODULES = {...,
    "autograd.numpy": (AUTOGRAD_NUMPY,
                       AUTOGRAD_NUMPY_DEFAULT,
                       AUTOGRAD_NUMPY_TRANSLATIONS,
                       ("import_module('autograd.numpy', "
                        "__import__kwargs={'fromlist': ('numpy',)})",)),
...}
```

which forces lambdify to pull in the autograd.numpy namespace.  The same code above then works correctly and produces:

```
f_lmbda = lambdify(x, f, modules="autograd.numpy")
f_jac = jacobian(f_lmbda)

In [149]: f_jac(1.)
Out[149]: 
array([[ 1.],
       [ 2.]])
```
as expected.

Is this a reasonable solution?  Should I create a PR for this?
