# 13739: Some issues with combsimp

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13739](https://github.com/sympy/sympy/issues/13739) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2017-12-13 |
| **Updated** | 2019-02-27 |

## Body

See https://stackoverflow.com/questions/47772976/python-sympy-plot-overflowerror-int-too-large-to-convert-to-float. 

I tried to use combsimp to simplify the expression and ran into some problems:

- If you try to simplify the expression as-is, it just hangs. I think it is trying to expand the factorial in the denominator as a polynomial. 

- If you replace 365 with `n`, it works, but doesn't give a good answer. 

- To get binomials instead of gammas, you have to set `x` to be `integer=True`, which is counterintuitive. I thought the point of separating combsimp and gammasimp was to avoid this ambiguity. 

- To actually get a binomial, you have to manually multiply and divide by `factorial(n)`:

```
>>> x = symbols('x', integer=True)
>>> 1 - combsimp(factorial(n) / ((n ** x) * factorial(n - x)*factorial(x)))*factorial(x)
1 - n**(-x)*binomial(n, x)*factorial(x)
```

- Ideally gammasimp would give me a beta as well. 



CC @ylemkimon 
