# 29673: A summation introduces spurious exp_polar and has seemingly wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29673](https://github.com/sympy/sympy/issues/29673) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-04-11 |
| **Updated** | 2026-05-01 |

## Body

The following example shows a summation that seems to calculate an incorrect result and introduces a spurious `exp_polar(0)` symbol even though all the variables involved are real numbers.

```
def hypexp(func, x, n, k):
    # Expected value of f(X/n) where X is a hypergeometric(2*n,k,n)
    # random variable
    r = S(0)
    i = symbols("i", integer=True, nonnegative=True)
    r = Sum(
        (func.subs(x, S(i) / n)) * binomial(n, i) * binomial(n, k - i), 
        (i, 0, n)
    )
    r = r.doit()
    r /= binomial(2 * n, k)
    return r

k,n=symbols('k n',integer=True)
x,z=symbols('x z',real=True)
br=-17*k**3/(64*n**3) + 3*k**2*z/(2*n**2) + 3*k**2/(64*n**2) - 3*k*z**2/n - k/(32*n) + 6*z**2*x - 6*z*x**2 + 5*x**3/2 - 3*x**2/4 + x/4
pprint(hypexp(br,x,n,k)) # Summation result with spurious 'exp_polar(0)'
print(hypexp(br.subs(n,2),x,n,k).subs(n,2).simplify()) # n is variable: incorrect result?
print(hypexp(br.subs(n,2),x,2,k).simplify()) # n is constant: correct result?
```

