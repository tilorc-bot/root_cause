# 24431: Integral of Fermi-Dirac or Bose-Einstein distribution cannot be evaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24431](https://github.com/sympy/sympy/issues/24431) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-12-27 |
| **Updated** | 2022-12-30 |

## Body

Hi,
I noticed that integrals over the Fermi-Dirac and Bose-Einstein distributions (from 0 to infinity weighted with energy squared) do not evaluate, although they can be calculated analytically.
I'm not sure how difficult it is to implement it or if another issue regarding this already exists (I tried searching for it but found nothing).
So I thought I mention it here:

``` 
import sympy
sympy.init_printing(use_unicode=False, wrap_line=False)
x = sympy.Symbol('x')
```

The integral over the Bose-Einstein distribution should be
`sympy.integrate(x**2 * 1/(sympy.exp(x)-1),(x,0,sympy.oo))`
which does not evaluate (correct would be 2 zeta(3) )

Similarly, the integral over the Fermi-Dirac distribution
`sympy.integrate(x**2 * 1/(sympy.exp(x)+1),(x,0,sympy.oo))`
does not evaluate, but should be 1.5 zeta(3)

