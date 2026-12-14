# 29862: making manualintegrate much faster (about 3x in tests time, more than 10x for rational expressions)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29862](https://github.com/sympy/sympy/issues/29862) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-10 |
| **Updated** | 2026-06-18 |

## Body

Hi everyone. I wanted to discuss the possibility of making the `manualintegrate` module significantly faster. This change would make rational integration much faster, and more generally the whole module would benefit from it. In fact, the test time, both for normal tests and slow tests, is reduced to about one third.

In particular, at the moment, when SymPy cannot solve an integral using the standard methods, it tries several rules at the same time through `alternatives`. This is what happens:


https://github.com/sympy/sympy/blob/301aa35b33dcfeee83387c7026b414a73a1c1109/sympy/integrals/manualintegrate.py#L2679-L2697

When integrating the expression normally with `integrate(f, x, manual=True)`, this is not noticeable, since only the first alternative is returned. However, the two alternatives that take the most time are `cancel` and `expand`.

In fact, every time we reach this point in the code, if the integral has not been solved earlier, we try both expanding and canceling the expression, and then integrate again. Although having several alternatives may seem useful, in practice it often just makes the expression less readable. This is because, recursively, we end up calling `partial_fractions_rule` again for rational expressions.

For example, trying now:


```python
In [4]: from sympy.integrals.manualintegrate import integral_steps

In [5]: f = (x - 1)*(x + 1)/x

In [6]: integral_steps(f, x)
Out[6]: AlternativeRule(integrand=(x - 1)*(x + 1)/x, variable=x, alternatives=[RewriteRule(integrand=(x - 1)*(x + 1)/x, variable=x, rewritten=x - 1/x, substep=AddRule(integrand=x - 1/x, variable=x, substeps=[PowerRule(integrand=x, variable=x, base=x, exp=1), ConstantTimesRule(integrand=-1/x, variable=x, constant=-1, other=1/x, substep=ReciprocalRule(integrand=1/x, variable=x, base=x))])), RewriteRule(integrand=(x - 1)*(x + 1)/x, variable=x, rewritten=(x**2 - 1)/x, substep=AlternativeRule(integrand=(x**2 - 1)/x, variable=x, alternatives=[URule(integrand=(x**2 - 1)/x, variable=x, u_var=_u, u_func=x**2, substep=ConstantTimesRule(integrand=(_u - 1)/(2*_u), variable=_u, constant=1/2, other=(_u - 1)/_u, substep=RewriteRule(integrand=(_u - 1)/_u, variable=_u, rewritten=1 - 1/_u, substep=AddRule(integrand=1 - 1/_u, variable=_u, substeps=[ConstantRule(integrand=1, variable=_u), ConstantTimesRule(integrand=-1/_u, variable=_u, constant=-1, other=1/_u, substep=ReciprocalRule(integrand=1/_u, variable=_u, base=_u))])))), RewriteRule(integrand=(x**2 - 1)/x, variable=x, rewritten=x - 1/x, substep=AddRule(integrand=x - 1/x, variable=x, substeps=[PowerRule(integrand=x, variable=x, base=x, exp=1), ConstantTimesRule(integrand=-1/x, variable=x, constant=-1, other=1/x, substep=ReciprocalRule(integrand=1/x, variable=x, base=x))]))]))])
```
The first alternative here returns `x**2/2 - log(x)`, while the second returns `x**2/2 - log(x**2)/2`.

This repetition of unnecessary steps seems to happen not only for rational functions, but also for other types of functions. My basic idea, in order to keep the change as conservative as possible, is to try `distribute_expand_rule` and `cancel_rule` as alternatives only if the previous expressions contain `DontKnowRule`. This is because applying these transformations rarely changes the conceptual steps needed to find the antiderivative. They simply rewrite the expression, while the recursive calls increase the complexity.

If the purpose of `manualintegrate` is to return human-like steps, this should still be a better result. After the change, it becomes:


```python
In [8]: integral_steps(f, x)
Out[8]: RewriteRule(integrand=(x - 1)*(x + 1)/x, variable=x, rewritten=x - 1/x, substep=AddRule(integrand=x - 1/x, variable=x, substeps=[PowerRule(integrand=x, variable=x, base=x, exp=1), ConstantTimesRule(integrand=-1/x, variable=x, constant=-1, other=1/x, substep=ReciprocalRule(integrand=1/x, variable=x, base=x))]))
```

Testing this on a rather large rational expression:

```python
f = ((u - (u**2 - 1)/(2*u + 3)) * (2*u**2 + 6*u + 2) / ((2*u + 3)*(u**2 - 1)))
```

we get the following portions of time taken by each alternative:

```text
substitution           0.0611 s  None
partial_fractions      0.4182 s  RewriteRule
cancel                 3.3042 s  RewriteRule
distribute_expand      2.6708 s  RewriteRule
```

So computing the integral would take less than half a second instead of more than 7 seconds on my machine. Moreover, the test time for normal tests goes from 35 seconds to 12 seconds, while the slow tests go from 110 seconds to 34 seconds.

All tests still pass, because, as I mentioned, when integrating, the first valid alternative is always taken. Giving up alternatives that almost always lead to identical integral steps seems like a good compromise to me, especially since the resulting steps also become much more readable. The speed improvement for rational functions is also significant, which is especially useful for rationalizing substitutions of radicals that eventually reach `manualintegrate`.

This could partially solve the problem mentioned in issue #28945.
