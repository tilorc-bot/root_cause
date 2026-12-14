# 16526: Integral inside sum gives index label error.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16526](https://github.com/sympy/sympy/issues/16526) |
| **State** | open |
| **Labels** | `concrete`, `integrals` |
| **Opened** | 2019-04-01 |
| **Updated** | 2019-04-01 |

## Body

Here's something I'm trying out based on this page: http://tutorial.math.lamar.edu/Classes/DE/FourierSineSeries.aspx

```
from sympy import *
f = Function('f')
B = IndexedBase('B')
x, L = symbols('x L', real=True)
n = Symbol('n', integer=True)
n = Idx(n, (0, oo))
Bn = Indexed('B', n)
m = Symbol('m', integer=True)
expr = sin(m*pi*x/L)
lhs=integrate(f(x)*expr,(x,-L,L))
rhs=Sum(Bn*integrate(expr*sin(n*pi*x/L), (x,-L,L)), n)
```
It crashes on the last line, stating that:

> TypeError: Idx object requires an integer label.

The Idx object does however have an explicitly set integer label. Further more, an expression as follows:
`
Sum(Bn*sin(n*pi*x/L),n)`

Works with no problems.

Is the fact that I am putting an integral inside the sum problematic? Is it just a minor syntax problem? Please let me know, thanks.
