# 2633: oo + oo*I should return zoo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2633](https://github.com/sympy/sympy/issues/2633) |
| **State** | open |
| **Labels** | `Needs Decision`, `simplify` |
| **Opened** | 2013-11-27 |
| **Updated** | 2021-11-19 |

## Body

Also sympy should not expand
`(1 + I)*oo` as `oo + I*oo`
What I understand is infinity with complex numbers is a half line in complex plane in a particular direction with infinite length. `(1+I)*oo` is a ray in the direction of `I + 1`, where as `oo + I*oo` can have any argument between `0` and `I` hence it should return `zoo`. We can see this by considering the limits to infinity. 
Suppose we have a complex number `c` as `x + I*x*a` where 'a' and 'x' are real numbers then we can write `oo + I*oo` as the value of `c` at the limit of x as it tends to infinity. Since 'a' can be any real number `c` can point to any direction. 

Though wolfram alpha does the same thing as sympy for such cases I think it is also doing it wrong.
http://www.wolframalpha.com/input/?i=Infinity+*++I+%2B+Infinity+*3

