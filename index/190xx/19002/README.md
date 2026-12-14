# 19002: Smith Normal Form error, Gaussian Integers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19002](https://github.com/sympy/sympy/issues/19002) |
| **State** | open |
| **Labels** | `matrices`, `polys` |
| **Opened** | 2020-03-29 |
| **Updated** | 2021-04-29 |

## Body

It looks like the `smith_normal_form()` function is unable to recognize that the entries of a matrix do in fact come from a PID. In particular, 
``` python
>>> from sympy import I
>>> from sympy.matrices import eye
>>> from sympy.matrices.normalforms import smith_normal_form
>>> A = I*eye(3, 4)
>>> smith_normal_form(A)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/jackmorris/sympy/sympy/matrices/normalforms.py", line 24, in smith_normal_form
    invs = invariant_factors(m, domain=domain)
  File "/Users/jackmorris/sympy/sympy/matrices/normalforms.py", line 48, in invariant_factors
    "The matrix entries must be over a principal ideal domain")
ValueError: The matrix entries must be over a principal ideal domain
```
I realize that I could just set domain to be the Gaussian integers, but is there any way that we could recognize that the Gaussian integers are the "smallest" ring that the entries of this matrix come from and then set that to be the domain?

