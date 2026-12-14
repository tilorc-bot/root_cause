# 20657: Support finding maximum of diff(diff(sin(exp(x))))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20657](https://github.com/sympy/sympy/issues/20657) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2020-12-24 |
| **Updated** | 2021-01-01 |

## Body

Currently, SymPy can't find the critical points, and therefore the maximum, of `diff(diff(sin(exp(x))))` via the `maximum` method, even though a relatively trivial maximum exists for this function as shown by plotting the function.  This should be supported.

```
In [89]: d=diff(diff(sin(exp(x))))

In [90]: maximum(d,x,Interval(0,1))
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
<ipython-input-90-b78748d3924e> in <module>()
----> 1 maximum(d,x,Interval(0,1))

/home/peter/sympy/sympy/calculus/util.py in maximum(f, symbol, domain)
    793             raise ValueError("Maximum value not defined for empty domain.")
    794 
--> 795         return function_range(f, symbol, domain).sup
    796     else:
    797         raise ValueError("%s is not a valid symbol." % symbol)

/home/peter/sympy/sympy/calculus/util.py in function_range(f, symbol, domain)
    196             if not iterable(solution):
    197                 raise NotImplementedError(
--> 198                         'Unable to find critical points for {}'.format(f))
    199             if isinstance(solution, ImageSet):
    200                 raise NotImplementedError(

NotImplementedError: Unable to find critical points for -exp(2*x)*sin(exp(x)) + exp(x)*cos(exp(x))

# Show numerical optima
In [92]: d.subs(x,nsolve(diff(d),0.5))
Out[92]: -5.74679154389890

In [95]: (-d).subs(x,nsolve(diff(-d),0.5))
Out[95]: 5.74679154389890
```

