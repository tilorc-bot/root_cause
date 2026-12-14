# 11584: Simplify problem, sqrt(t*t)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11584](https://github.com/sympy/sympy/issues/11584) |
| **State** | open |
| **Labels** | `Wontfix`, `simplify` |
| **Opened** | 2016-09-05 |
| **Updated** | 2021-01-05 |

## Body

Hi all, well one of the greats things in SymPy its it doesn't simplify sqrt, so its posible use it for multiples solutions, but actually this causes a problem (it can be fixed i think), its for example this:

```
>>> x = Symbol("x")
>>> simplify(sqrt(x*x))
sqrt(x**2)
```

its true but i think the problem we can appreciate better with this little change:

```
>>> x = Symbol("x")
>>> simplify(sqrt(x*x)/x)
sqrt(x**2)/x
```

there its a problem, sympy can't simplify that expression, the result should be `sqrt(1)` with both solutions, -1 and 1.
So i think its safely extract expressions from sqrt while we keep the sqrt with both solutions and one rule, in this example:

```
sqrt(t**2)+sqrt(t**4)/t**2
t*sqrt(1)+t*sqrt(1)
t*(sqrt(1)+sqrt(1))
```

here, we can't factor sqrt(1) to something like this: `sqrt(1)+sqrt(1)==2*sqrt(1)` that is wrong, every sqrt have their own 2 solutions, so the last expression in the example, have 4 solutions.

This happens to me with this expression:

```
sqrt((1 + g(t)**2/f(t)**2)/(f(t)**2 + g(t)**2))*f(t)*Derivative(g(t), t, t)
```

because we can't simplify it while the simplification is

```
Derivative(g(t), t, t)sqrt(1)
```

Other way is maybe use a number identifier with sqrt, to know when some expressions come from the same sqrt, in that cases we can use factor in that expression:

```
sqrt((a+b)**2, 1) %% 1 es the identifier
sqrt(1, 1)*(a+b)
sqrt(1, 1)*a+sqrt(1, 1)*b
```

There is correct use factor because both sqrt have the same origin.

Well, Thx, Cya.

