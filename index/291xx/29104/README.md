# 29104: [feat] simple way to replace generator with symbol in an expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29104](https://github.com/sympy/sympy/issues/29104) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2026-02-04 |
| **Updated** | 2026-02-04 |

## Body

There are several different occasions (solve, degree calculation) when it is advantageous to replace a given non-Symbol generator with a Symbol but doing so can be tricky depending on whether you are using subs or xreplace:
```
+--------------------------------------+-------------------------------------+
| x                                    | e=exp(x)                            |
+--------------------------------------+-------------------------------------+
| (1/x + x).subs(x, y)                 | (1/e + e).subs(e, y)                |
| → y + 1/y                            | → y + 1/y                           |
+--------------------------------------+-------------------------------------+
| (1/x + x).subs(1/x, y)               | (1/e + e).subs(1/e, y)              |
| → y + 1/y                            | → y + 1/y                           |
+--------------------------------------+-------------------------------------+
| (1/x + x).xreplace({1/x: y})         | (1/e + e).xreplace({1/e: y})        |
| → x + y                              | → y + exp(x)                        |
+--------------------------------------+-------------------------------------+
| (1/x + x).xreplace({x: y})           | (1/e + e).xreplace({e: y})          |
| → y + 1/y                            | → y + exp(-x)                       |
+--------------------------------------+-------------------------------------+
```
The problem with passing an arbitrary expression to Poly is
* it does not always flag when there are dependent generators
* generators are not a symbol

e.g.
```python
>>> from sympy import *
>>> x = Symbol('x')
>>> e = exp(x)
>>> y = Symbol('y')

>>> Poly(e*(1 + 1/e), e, expand=False)
Poly((exp(x) + 1)*exp(-x)*(exp(x)), exp(x), domain='ZZ(exp(x))')

>>> _.as_expr()
exp(x) + 1

>>> Poly(x*(1 + 1/x), 1/e, expand=False)
Traceback (most recent call last):
...
sympy.polys.polyerrors.PolynomialError: 1 + exp(-x) contains an element of the set of generators.
```
Maybe there is a way to let Poly work with the unexpanded expression and then resolve the generators that are identified. I am not sure.
```python
>>> Poly((1 + e)**2, expand=False)
Poly((exp(x) + 1)**2, exp(x) + 1, domain='ZZ')

>>> _.subs({e + 1: y})
Poly(y**2, y, domain='ZZ')

>>> _.subs(y, y + 1)
Poly((y + 1)**2, y + 1, domain='ZZ')

>>> _.as_expr()
(y + 1)**2
```
<details><summary>Click here to see suggested `xpoly`</summary>

```python
def _xpoly(f, gen, strict=True):
    """Return an expression where gen has been replaced with x**n
    where n is a positive integer.

    Examples
    ========

    >>> f=_xpoly

    _xpoly will replace the given generator and (by default) will verify
    that the result is a polynomial in that generator and confirm that
    it is independent of any other generators. The new function, variable,
    and Poly of the function are returned.

    >>> eq = x**4 + 2*x**2 + 1
    >>> F, _, P = f(eq, x**2)
    >>> F
    _**2 + 2*_ + 1
    >>> P
    Poly(_**2 + 2*_ + 1, _, domain='ZZ')

    No error is reported if any non-linearity is superficial. In the
    following, expansion gives the linear expression ``1 + x``:

    >>> fv, v = f(x*(1 + 1/x), x)
    (_*(1 + 1/_), _, Poly(_ + 1, _, domain='ZZ'))

    An error is raised if the substitution does not
    produce an expression that is polynomial unless ``strict``
    is set to False.

    >>> f(x + 1/x, x, strict=False)
    (_ + 1/_, _)
    >>> f(x + 1/x, x, strict=True)
    Traceback (most recent call last):
    ...
    AssertionError: ('nonpolynomial', _ + 1/_)

    An error is also raised if there is dependency between
    generators (detected when free symbols of the generator remain
    after the change of variables).

    >>> f(exp(-x) + x, exp(x))
    Traceback (most recent call last):
    ...
    AssertionError: ('dependent generators', x + 1/_)

    >>> f(exp(x + y) + x, exp(x + y))
    Traceback (most recent call last):
    ...
    AssertionError: ('dependent generators', _ + x)
    """

    from sympy.functions.elementary.exponential import exp

    b, e = gen.as_base_exp()
    if e.is_zero:
        raise TypeError('invalid generator')

    x = Dummy('')

    def repl(p):
        bb, ee = p.as_base_exp()
        if bb != b:
            return p  # what if it has gen but q is not Integer XXX
        q = ee/e
        # For degree(), we require polynomial powers in gen:
        if q.is_Integer and (q >= 0 or p.func == exp):
            return S.One if q == 0 else x**q
        return p

    fx = f.replace(
        lambda p: (p.is_Pow or p.func == exp) and p.as_base_exp()[0] == b,
        repl
    )

    # convert occurrences that were not powers.
    if not gen.is_Pow:
        fx = fx.xreplace({gen: x})

    if strict:
        # confirm that we now have a Poly in gen
        p = poly_from_expr(fx)[0]
        # polynomial check
        assert p.as_expr().is_polynomial(x), ('nonpolynomial', fx)
        # no symbolic interdependence
        assert not p.free_symbols & gen.free_symbols, ('dependent generators', fx)
        return fx, x, p
    return fx, x
```
</details>
