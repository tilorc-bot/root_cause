# 7051: Sympy cannot compute the integral of sqrt(tan(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7051](https://github.com/sympy/sympy/issues/7051) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals`, `polys`, `simplify` |
| **Opened** | 2013-07-23 |
| **Updated** | 2021-11-19 |

## Body

```
Sympy gives up on integrate(sqrt(tan(x)),x) and returns it unevaluated.

Mathematica answers (in Sympy notation):

-2*atan(1-sqrt(2)*sqrt(tan(x))) + 2*atan(sqrt(2)*sqrt(tan(x))+1) + log(tan(x)-sqrt(2)*sqrt(tan(x))+1) - log(tan(x)+sqrt(2)*sqrt(tan(x))+1))/(2*sqrt(2))

Trying to check Mathematica's answer in Sympy, by doing
  simplify(diff(that_thing,x) - sqrt(tan(x)))
does not give 0, but plotting the difference shows it is zero from 0 to pi/2.

Maxima gives the answer (again, in Sympy notation):

2*(-log(tan(x)+sqrt(2)*sqrt(tan(x))+1)/2**(S(5)/2)
        +log(tan(x)-sqrt(2)*sqrt(tan(x))+1)/2**(S(5)/2)
        +atan((2*sqrt(tan(x))+sqrt(2))/sqrt(2))/2**(S(3)/2)
        +atan((2*sqrt(tan(x))-sqrt(2))/sqrt(2))/2**(S(3)/2))

and computing in Sympy
  simplify(diff(that_thing,x) - sqrt(tan(x)))
does produce 0.
```

Original issue for #7051: http://code.google.com/p/sympy/issues/detail?id=3952
Original author: https://code.google.com/u/113832630270995956410/

