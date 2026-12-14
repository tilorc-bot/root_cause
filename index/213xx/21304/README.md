# 21304: Poly should choose radical as generator if possible

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21304](https://github.com/sympy/sympy/issues/21304) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-04-12 |
| **Updated** | 2021-10-16 |

## Body

The following was written by @oscarbenjamin in response to a comment [here](https://github.com/sympy/sympy/pull/21276#issuecomment-817969856) about trying to recognize expressions that can be written as factors of independent generators, e.g. `(cos(x)  - 1)*(x - 2)` which has generator `cos(x)` and `x` but they appear independently in different factors. One could also imagine the `cos(x)` being replaced with `sqrt(x)`:

> Poly doesn't handle square roots of symbols very well:
```python
In [53]: Poly(sqrt(x) + x)
Out[53]: Poly(x + (sqrt(x)), x, sqrt(x), domain='ZZ')

In [54]: Poly(sqrt(x) + x, sqrt(x))
Out[54]: Poly((sqrt(x)) + x, sqrt(x), domain='ZZ[x]')
```
> There are two possible approaches to handling that in Poly:

>Identify sqrt(y) as a generator and recognise y as sqrt(y)**2. This is a relatively simple approach that reduces such expressions to multivariate polynomials that have well used routines. This works even if the coefficients are EX domain (in so far as anything does).

> Construct an extension field so the domain is QQ[y,t]/(t**2-y). This can be done but there is less code for implementing such a domain and it doesn't necessarily combine well with other more complicated expressions.
Your last example can be factored by manually implementing 1.:
```python
In [49]: a, b, c, x = symbols('a, b, c, x')

In [50]: eq = expand((sqrt(x)-a)*(sqrt(x)-b)*(x-c))

In [51]: eq
Out[51]: 
                             3/2               3/2          2
-a⋅b⋅c + a⋅b⋅x + a⋅c⋅√x - a⋅x    + b⋅c⋅√x - b⋅x    - c⋅x + x 

In [52]: eq.subs(sqrt(x), t).factor().subs(t, sqrt(x))
Out[52]: (-a + √x)⋅(-b + √x)⋅(-c + x)
```
> The extension approach is needed for more complicated examples where it isn't possible to just substitute out one symbol of interest e.g. if you have sqrt(x-1) and sqrt(x-2) etc.

