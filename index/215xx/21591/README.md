# 21591: How to write a function with signature f(vector) -> vector

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21591](https://github.com/sympy/sympy/issues/21591) |
| **State** | open |
| **Labels** | `core`, `vector` |
| **Opened** | 2021-06-08 |
| **Updated** | 2021-06-13 |

## Body

I am trying to do automatic vector/matrix differentiation with sympy. What I want is basically a undefined vector function that returns a vector. My current workaround is the following:

```
from sympy import symbols, MatrixSymbol, Function, diff

phi = Function('phi')
W = MatrixSymbol('W', m, m)
u = MatrixSymbol('u', m, 1)
r = u.applyfunc(phi)
ex = u - W*r

diff(ex, u)
```

However, this writes a very clumsy differential version of `d phi(d)/dd` that is a bit too detailed for my case, but instead I would like it to write only `phi'(u)` or `d phi/d u`. Is there a way to do this? Something like:

```
phi = Function('phi', out_shape=(m,1))
r = phi(u) # returns a MatrixSymbol dependent on u of shape (m, 1)
```
