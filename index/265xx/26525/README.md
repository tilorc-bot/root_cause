# 26525: hyperexpand bad output called on I*meijerg(((1, x + 2), ()), ((x + S(1)/2,), (0,)), z*exp_polar(I*pi))*exp(-I*pi*x)/(2*sqrt(pi))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26525](https://github.com/sympy/sympy/issues/26525) |
| **State** | open |
| **Labels** | `integrals.meijerg`, `simplify` |
| **Opened** | 2024-04-21 |
| **Updated** | 2024-04-29 |

## Body

Here's an example where hyperexpand changes the numerical evaluation of its input. The origin of the expression in the title is obscure (see below). I'm also not sure if the bad output of hyperexpand is just a bug or if it represents an undocumented could-not-expand error state (I'd guess it's a bug). 

```python
from sympy import *
x = Symbol("x", real=True)
z = Symbol("z", real=True)
res = I*meijerg(((1, x + 2), ()), ((x + S(1)/2,), (0,)), z*exp_polar(I*pi))*exp(-I*pi*x)/(2*sqrt(pi))
hyp = hyperexpand(res)  # I*(-2*sqrt(pi)*z**(x + 1)*exp(-I*pi*(-x - 1))*gamma(x + 1)*hyper((-1/2, -x - 1), (-x,), 1/z)/gamma(x + 2) + gamma(-x - 1)*gamma(x + 1/2))*exp(-I*pi*x)/(2*sqrt(pi))
print(res.subs(x,0).subs(z,0).evalf())  # 0
print(hyp.subs(x,0).subs(z,0).evalf())  # zoo
print(res.subs(x,0).subs(z,1))  # I*meijerg(((1, 2), ()), ((1/2,), (0,)), exp_polar(I*pi))/(2*sqrt(pi))
print(res.subs(x,0).subs(z,1).evalf())  # 1.57079632679490
print(hyp.subs(x,0).subs(z,1))  # I*(2*sqrt(pi)*hyper((-1, -1/2), (0,), 1) + zoo)/(2*sqrt(pi))
print(hyp.subs(x,0).subs(z,1).evalf())  # nan  
print(res.subs(x,1).subs(z,1).evalf())  # 0.392699081698724
print(hyp.subs(x,1).subs(z,1).evalf())  # nan
```

This is related to #26477 but is a separate issue. Fixing the above bug won't affect #26477 for various reasons.

Aside: Steps to obtain the expression in issue title:
1) use an older copy of sympy. say about 2 years old.
1) use the modified meijerint_indefinite (that returns 2 results) provided by @haru-44 in #26477
2) disable the call to hyperexpand here: https://github.com/sympy/sympy/blob/a3659be9e1988f3a114bb2bcd98c9c76043cab4e/sympy/integrals/meijerint.py#L1736
     that is, replace
```
r = hyperexpand(r.subs(t, a*x**b), place=place)
```
with
```
r = r.subs(t, a*x**b)
```

4) repeat the call to meijerint_indefinite from issue #26477. that is call `meijerint_indefinite(z**(x - Rational(1, 2))*sqrt(1 - z), z)` . One of the 2 results is in the issue title (the other result isn't mangled by hyperexpand).

edit: The "could-not-expand" comments above are based on meijerint checking for and discarding symbolic nan and zoo in various places - but that seems to be a red herring wrt this issue. 
