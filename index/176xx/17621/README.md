# 17621: Solve for nonlinear underdetermined solutions gives finite solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17621](https://github.com/sympy/sympy/issues/17621) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-09-17 |
| **Updated** | 2019-09-17 |

## Body

```julia
In [1]: r, theta = symbols('r, theta')

In [3]: eq1 = Eq(r*cos(theta), r); eq2 = Eq(r*sin(theta), 0)

In [4]: eq1
Out[4]: r⋅cos(θ) = r

In [5]: eq2
Out[5]: r⋅sin(θ) = 0

In [6]: solve([eq1, eq2], [r, theta])
Out[6]: [(0, π), (0, θ), (r, 0)]
```
The solutions returned here are all valid solutions. In fact as long as either r or theta is zero then the equations are solved.

Taking eq2 we can say that either `r=0` or `sin(theta)=0`. If `r=0` then eq1 is trivially satisfied so theta can be anything. This gives one family of solutions `(0, theta)`.

Taking `sin(theta)=0` gives `theta=0,pi` (in solve which only considers one period). Substituting that into eq1 we find that if `theta=pi` then `r=0` which gives `(0, pi)` as a solution. This is a special case of `(0, theta)` though so isn't needed. Taking `theta=0` makes `eq1` trivially satisfied again so `r` can be anything. This gives the other family of solutions `(r, 0)`.

So I think that solve should return `[(0, theta), (r, 0)]`. This is easily found from the approach above just by enumerating the possibilities from separable eq2. I don't know that that technique is implemented anywhere in `solve` but it would be useful for this and also for something like #16949 
