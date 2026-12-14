# 31320: integrate returns 0 for a constant times a Sum of DiracDelta terms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31320](https://github.com/sympy/sympy/issues/31320) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-25 |
| **Updated** | 2026-11-25 |

## Body

'integrate' returns 0 for a constant times a 'Sum' of 'DiracDelta' terms:

```python
>>> from sympy import DiracDelta, Sum, Symbol, integrate
>>> x, y = Symbol('x'), Symbol('y')
>>> f = Sum(DiracDelta(x - y), (y, 1, 3))
>>> integrate(f, (x, 0, 5))
3
>>> integrate(f/2, (x, 0, 5))
0
```

The second result should be 3/2.

The same thing makes this probability come out as 0:

```python
>>> from sympy import S
>>> from sympy.stats import P, Uniform, Geometric
>>> U = Uniform('U', 0, 2)
>>> G = Geometric('G', S.Half)
>>> P(U - G <= -1)
0
```

By hand, P(U <= G - 1) = sum over g >= 1 of P(G = g) P(U <= g - 1). The g = 1 term is 0, g = 2 gives (1/4)(1/2), and every g >= 3 has P(U <= g - 1) = 1, with P(G >= 3) = 1/4. Total 1/8 + 1/4 = 3/8. The density of U - G is built as an expectation of 'DiracDelta', which ends up as 'integrate(Sum(...)/2, (U, 0, 2))', the case above.

Cause: 'doit' replaces x with a positive Dummy, because both limits are nonnegative. 'meijerint_indefinite' then tries the shift points from '_find_splitting_points'. That function finds 'x - y' inside the Sum and returns 'y', which is the summation index. 'f.subs(x, x + y)' does not rename the index, so 'DiracDelta(x - y)' becomes 'DiracDelta(x)', which is 0 for positive x. With no constant factor the integrand is a bare Sum, and 'Integral.doit' moves the integral inside the Sum before meijerint is reached. That is why only the first call gives the right answer.

Related: item I6 in #31287 ('subs' does not rename bound variables).

