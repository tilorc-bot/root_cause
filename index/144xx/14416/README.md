# 14416: Prime notation for derivatives of undefined functions in one variable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14416](https://github.com/sympy/sympy/issues/14416) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-03-07 |
| **Updated** | 2019-02-13 |

## Body

The [Physics module printer](http://docs.sympy.org/latest/modules/physics/vector/api/printing.html) provides dot-notation for `dynamicsymbols`. Should it be possible to get something like this when pretty- or latex- printing regular SymPy expressions with derivatives? For general expressions the d/dx notation seems necessary, but the derivatives of undefined functions could well be printed as `f'(x)`. Something like
```
init_printing(derivative='prime')
f(x).diff()                    #  f'(x)   in some form
f(x).diff().subs(x, 3)   #  f'(3)   in some form
```
This looks like a specialized case but undefined single variable functions do come up a lot, and the full notation 
```
\left. \frac{d}{d x} f{\left (x \right )} \right|_{\substack{ x=3 }}
```
gets cumbersome when there are many instances of such derivatives in a formula. 

It seems typical to use primes for the first three derivatives, and subscripts after that `f', f'', f''', f^{(4)}, ...` in LaTeX.   `derivative='dot'` could also be an option, although placing dots is more of a headache (especially in pretty without Unicode).

