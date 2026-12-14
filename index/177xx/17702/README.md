# 17702: Simplify expression with hypergeometric function fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17702](https://github.com/sympy/sympy/issues/17702) |
| **State** | open |
| **Labels** | `functions`, `simplify` |
| **Opened** | 2019-10-05 |
| **Updated** | 2019-10-06 |

## Body

This expression should simplify to zero:
```
C1, C2 = symbols('C1, C2')

ex = 12005*C1*x**(256/49)*hyper((3/2, 7/3), (23/7,), x**(2/7)) + 34300*C1*x**(242/49)*hyper((1/2, 4/3), (16/7,), x**(2/7)) - 48020*C1*x**(242/49)*hyper((3/2, 7/3), (23/7,), x**(2/7)) + 52920*C1*x**(228/49)*hyper((-1/2, 1/3), (9/7,), x**(2/7)) - 155820*C1*x**(228/49)*hyper((1/2, 4/3), (16/7,), x**(2/7)) + 72030*C1*x**(228/49)*hyper((3/2, 7/3), (23/7,), x**(2/7)) - 158760*C1*x**(214/49)*hyper((-1/2, 1/3), (9/7,), x**(2/7)) + 261660*C1*x**(214/49)*hyper((1/2, 4/3), (16/7,), x**(2/7)) - 48020*C1*x**(214/49)*hyper((3/2, 7/3), (23/7,), x**(2/7)) + 158760*C1*x**(200/49)*hyper((-1/2, 1/3), (9/7,), x**(2/7)) - 193060*C1*x**(200/49)*hyper((1/2, 4/3), (16/7,), x**(2/7)) + 12005*C1*x**(200/49)*hyper((3/2, 7/3), (23/7,), x**(2/7)) - 52920*C1*x**(186/49)*hyper((-1/2, 1/3), (9/7,), x**(2/7)) + 52920*C1*x**(186/49)*hyper((1/2, 4/3), (16/7,), x**(2/7)) + 2178*C2*x**(36/7)*hyper((17/14, 43/21), (19/7,), x**(2/7)) + 4356*C2*x**(34/7)*hyper((3/14, 22/21), (12/7,), x**(2/7)) - 8712*C2*x**(34/7)*hyper((17/14, 43/21), (19/7,), x**(2/7)) + 11880*C2*x**(32/7)*hyper((-11/14, 1/21), (5/7,), x**(2/7)) - 24948*C2*x**(32/7)*hyper((3/14, 22/21), (12/7,), x**(2/7)) + 13068*C2*x**(32/7)*hyper((17/14, 43/21), (19/7,), x**(2/7)) - 35640*C2*x**(30/7)*hyper((-11/14, 1/21), (5/7,), x**(2/7)) + 48708*C2*x**(30/7)*hyper((3/14, 22/21), (12/7,), x**(2/7)) - 8712*C2*x**(30/7)*hyper((17/14, 43/21), (19/7,), x**(2/7)) - 11880*C2*x**(26/7)*hyper((-11/14, 1/21), (5/7,), x**(2/7)) + 11880*C2*x**(26/7)*hyper((3/14, 22/21), (12/7,), x**(2/7)) + 35640*C2*x**4*hyper((-11/14, 1/21), (5/7,), x**(2/7)) - 39996*C2*x**4*hyper((3/14, 22/21), (12/7,), x**(2/7)) + 2178*C2*x**4*hyper((17/14, 43/21), (19/7,), x**(2/7))
```
It doesn't simplify though:
```julia
In [34]: simplify(ex) == ex                                                                                                                                   
Out[34]: True

In [35]: ex.equals(0)
```
This causes `checkodesol` to fail here:
https://github.com/sympy/sympy/pull/17603#discussion_r331742347
