# 9483: Boundary values of analytic functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9483](https://github.com/sympy/sympy/issues/9483) |
| **State** | open |
| **Labels** | `functions`, `integrals`, `integrals.meijerg` |
| **Opened** | 2015-06-07 |
| **Updated** | 2026-09-05 |

## Body

Fourier (and related) integral transforms often lead to complicated
expressions involving multiple-valued functions. For example,

```
>>> g = fourier_transform(Heaviside(x)/(x**2 + 1), x, k)
>>> g
-(2*I*Shi(2*pi*k) - pi)*cosh(2*pi*k)/2 + I*(2*Chi(2*pi*k) + I*pi)*sinh(2*pi*k)/2
```

This is formally correct but hard to use for actually computing
values of the transform.

```
>>> g.subs(k, 1).n()
0.00293337218346674 - 0.17007658668326*I
>>> g.subs(k, -1).n()
1682.29371768305 + 0.17007658668326*I
```

Since the Fourier transform of a real function is Hermitian symmetric,
these two values should be complex conjugates of each other.

To see what is going on, consider the integral defining the transform.

```
>>> integrate(exp(-2*pi*I*x*k)/(x**2 + 1), (x, 0, oo))
Piecewise((-(I*Shi(2*pi*k) - pi/2)*cosh(2*pi*k) + I*(Chi(2*pi*k) + I*pi/2)*sinh(2*pi*k), Abs(periodic_argument(exp_polar(I*pi)*polar_lift(k)**2, oo)) <= pi), (Integral(exp(-2*I*pi*k*x)/(x**2 + 1), (x, 0, oo)), True))
```

The condition says that `|pi + 2arg(k)| <= pi`, or explicitly
`-pi <= arg(k) <= 0`; in other words, `k` is in the lower complex
half-plane. For `k` in the upper half-plane, the integral is
divergent.

The critical point here is the behaviour of the hyperbolic cosine
integral `Chi`. It is a multiple-valued function with a branch cut
along the negative real axis. Its principal value on the cut is
defined as the limit from above. In this case, however, the limit
from below would be needed for the correct value of the Fourier
transform.

I have previously intended to solve the issue by extending the
functionality of `polar_lift` (#8712). However, another problem
arises. The majority of the 'ordinary' single-valued functions, such
as `sinh` and `cosh` above, cannot handle polar arguments. In
principle, this could be remedied by unpolarifying their arguments at
entry to the `eval` routines, but given the large number of such
functions that would hardly be practical.

I now think that the boundary values would be best implemented by
means of separate class methods of the type
`Chi.boundary_values_on_reals` with an additional argument indicating
upper/lower boundary. Alternatively, one could define functions such as 
`Chi.lower_boundary_values`. These functions would typically return
a Piecewise expression. Only proper names for them remain to be found.

Suggestions?

Note: Boundary values of analytic functions (with singularities on the
real axis) can also be used to represent 'generalized functions' such as
Dirac delta and distributions (and even more general [hyperfunctions](http://en.wikipedia.org/wiki/Hyperfunction)).

