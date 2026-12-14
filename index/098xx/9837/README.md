# 9837: integral transform fails for complex substitution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9837](https://github.com/sympy/sympy/issues/9837) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-08-18 |
| **Updated** | 2019-03-21 |

## Body

Attempting to do substitutions on a symbolic integral (`Integral.transform`) fails when the expression to substitute is complex, even in the simplest cases. Consider this example:

``` python
In [122]: Integral(z).transform(z,exp(I*t))
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-122-c381c802c5d1> in <module>()
----> 1 Integral(z).transform(z,exp(I*t))

/usr/local/lib/python3.4/site-packages/sympy/integrals/integrals.py in transform(self, x, u)
    300             pdiff, reps = posify(u - x)
    301             puvar = uvar.subs([(v, k) for k, v in reps.items()])
--> 302             soln = [s.subs(reps) for s in solve(pdiff, puvar)]
    303             if not soln:
    304                 raise ValueError('no solution for solve(F(x) - f(u), u)')

/usr/local/lib/python3.4/site-packages/sympy/integrals/integrals.py in <listcomp>(.0)
    300             pdiff, reps = posify(u - x)
    301             puvar = uvar.subs([(v, k) for k, v in reps.items()])
--> 302             soln = [s.subs(reps) for s in solve(pdiff, puvar)]
    303             if not soln:
    304                 raise ValueError('no solution for solve(F(x) - f(u), u)')

AttributeError: 'tuple' object has no attribute ‚subs'
```

Problem is in the use of `posify` (line 300 in `integrals.py`).
`posify` marks variables as positive, which makes no sense for complex expressions and causes the solver to fail.

I replaced lines 300-302, the call to `posify` and some variable substitutions that go along with it with this simple-minded one liner:

``` python
            # pdiff, reps = posify(u - x)
            # puvar = uvar.subs([(v, k) for k, v in reps.items()])
            # soln = [s.subs(reps) for s in solve(pdiff, puvar)]
            soln = [s for s in solve(u-x, uvar)]
```

And it works as expected. Not sure what I broke in the process, and why `posify` was introduced here in the first place, but there should be a guard checking for complex expressions here.

