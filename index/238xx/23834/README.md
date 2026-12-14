# 23834: control output of `solve_undetermined_coeffs`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23834](https://github.com/sympy/sympy/issues/23834) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2022-07-26 |
| **Updated** | 2022-08-12 |

## Body

`solve_undetermined_coeffs` can be used to find solutions to equations made by matching terms in an expression, e.g. to determine `(a, b) = (2, 3)` for `a*x  + b - 2*x - 3`. There is currently no check that there is a single solution and the output can be other than the dictionary shown in the docstring if the system is nonlinear in the coefficients to be determined.
```python
>>> from sympy.abc import x, h, p, k, a, b, c
>>> eq = a*x**2 + b*x + c - ((x - h)**2 + 4*p*k)/4/p
>>> eq.as_numer_denom()[0].expand()
4*a*p*x**2 + 4*b*p*x + 4*c*p - h**2 + 2*h*x - 4*k*p - x**2  # contains h**2 and cross-term p*k
>>> solve_undetermined_coeffs(eq, (a,b,c), x)  # it is linear in a,b,c
{a: 1/(4*p), b: -h/(2*p), c: (h**2 + 4*k*p)/(4*p)}
>>> solve_undetermined_coefffs(eq, (h, p, k), x)
[(-b/(2*a), 1/(4*a), (4*a*c - b**2)/(4*a))]
```
Because this function calls to `solve` without specifying output, even though there is a single solution, because there was a nonlinear expression, the list-of-tuple form is returned.

It seems like this function could always be made to return a single solution (or perhaps to return a list of 1 or more solutions if enabled).

In addition, there is no way to handle coefficients appearing on different generators of a symbol 
```python
>>> None is solve_undetermined_coeffs(cos(x)*a-2*cos(x)+b*x-3*x, (a,b),x)
True
```
or for multiple symbols
```
>>> solve_undetermined_coeffs(2*x + 3*x*y - a*x - b*x*y, (a,b), x)
{a: -b*y + 3*y + 2}  <--- expecting {a:2, b: 3}
```
