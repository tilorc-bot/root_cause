# 6203: Expectation value of random variables raises maximum recursion depth exceeded

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6203](https://github.com/sympy/sympy/issues/6203) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2012-02-26 |
| **Updated** | 2020-07-06 |

## Body

```
Define the random variables:

X = Normal(0,1)
Y = Normal(0,1)
Z = Normal(0,1)

And now the transformed variable:

W = sqrt(X**2+Y**2+Z**2)

Ask for the expectation:

E(X)

The answer is:

RuntimeError: maximum recursion depth exceeded while calling a Python object

Which originated from the poly module, the last function calls are all:

densebasic.pyc in dmp_from_dict(f, u, K)
    993     n, v, h = max(coeffs.iterkeys()), u-1, []
    994 
--> 995     for k in xrange(n, -1, -1):
    996         coeff = coeffs.get(k)
    997 

BTW: W can be expressed as a Maxwell distribution. How can we teach
sympy to recognize such things? But this is another story ...
```

Original issue for #6203: http://code.google.com/p/sympy/issues/detail?id=3104
Original author: https://code.google.com/u/107490137238222069432/
Original owner: https://code.google.com/u/107490137238222069432/

