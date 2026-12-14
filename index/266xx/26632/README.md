# 26632: RecursionError in sympy.solvers.inequalities.reduce_inequalities with custom function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26632](https://github.com/sympy/sympy/issues/26632) |
| **State** | open |
| **Labels** | `Wrong Result` |
| **Opened** | 2024-05-28 |
| **Updated** | 2024-05-29 |

## Body

```
import sympy
from sympy import S

# Python-style modulus: take sign from RHS
class PythonMod(sympy.Function):
    nargs = (2,)

    is_integer = True

    @classmethod
    def eval(cls, p, q):
        pass

s0 = sympy.Symbol('s0', integer=True)
exprs = [
    s0 >= 2,
    sympy.Eq(PythonMod(2*s0 + 3, s0 - 3), 0),
    s0 <= 100
]

sympy.solvers.inequalities.reduce_inequalities(exprs, s0)

```

fails with

```
Traceback (most recent call last):
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 211, in _parallel_dict_from_expr_if_gens
    monom[indices[base]] = exp
KeyError: PythonMod(2*s0 + 3, s0 - 3)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/solvers/inequalities.py", line 809, in _solve_inequality
    p = Poly(expr, s)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 182, in __new__
    return cls._from_expr(rep, opt)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 311, in _from_expr
    rep, opt = _dict_from_expr(rep, opt)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 368, in _dict_from_expr
    rep, gens = _dict_from_expr_if_gens(expr, opt)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 307, in _dict_from_expr_if_gens
    (poly,), gens = _parallel_dict_from_expr_if_gens((expr,), opt)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 216, in _parallel_dict_from_expr_if_gens
    raise PolynomialError("%s contains an element of "
sympy.polys.polyerrors.PolynomialError: PythonMod(2*s0 + 3, s0 - 3) contains an element of the set of generators.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 211, in _parallel_dict_from_expr_if_gens
    monom[indices[base]] = exp
KeyError: PythonMod(2*s0 + 3, s0 - 3)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/solvers/inequalities.py", line 247, in reduce_rational_inequalities
    (numer, denom), opt = parallel_poly_from_expr(
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 4411, in parallel_poly_from_expr
    return _parallel_poly_from_expr(exprs, opt)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 4462, in _parallel_poly_from_expr
    reps, opt = _parallel_dict_from_expr(exprs, opt)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 332, in _parallel_dict_from_expr
    reps, gens = _parallel_dict_from_expr_if_gens(exprs, opt)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polyutils.py", line 216, in _parallel_dict_from_expr_if_gens
    raise PolynomialError("%s contains an element of "
sympy.polys.polyerrors.PolynomialError: PythonMod(2*s0 + 3, s0 - 3) contains an element of the set of generators.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/solvers/inequalities.py", line 818, in _solve_inequality
    rv = reduce_rational_inequalities([[ie]], s)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/solvers/inequalities.py", line 250, in reduce_rational_inequalities
    raise PolynomialError(filldedent('''
sympy.polys.polyerrors.PolynomialError: 
only polynomials and rational functions are supported in this context.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/Users/ezyang/Dev/labs/sympy_repro.py", line 21, in <module>
    sympy.solvers.inequalities.reduce_inequalities(exprs, s0)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/solvers/inequalities.py", line 981, in reduce_inequalities
    rv = _reduce_inequalities(inequalities, symbols)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/solvers/inequalities.py", line 919, in _reduce_inequalities
    other.append(_solve_inequality(Relational(expr, 0, rel), gen))
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/solvers/inequalities.py", line 820, in _solve_inequality
    rv = solve_univariate_inequality(ie, s)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/solvers/inequalities.py", line 482, in solve_univariate_inequality
    period = periodicity(e, gen)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/calculus/util.py", line 520, in periodicity
    period = periodicity(g, symbol)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/calculus/util.py", line 520, in periodicity
    period = periodicity(g, symbol)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/calculus/util.py", line 520, in periodicity
    period = periodicity(g, symbol)
  [Previous line repeated 955 more times]
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/calculus/util.py", line 426, in periodicity
    f = f.simplify()
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/basic.py", line 1767, in simplify
    return simplify(self, **kwargs)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/simplify/simplify.py", line 615, in simplify
    expr = expr.replace(
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/basic.py", line 1581, in replace
    rv = walk(self, rec_replace)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/basic.py", line 1566, in walk
    rv = F(rv)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/basic.py", line 1574, in rec_replace
    v = _value(expr, result)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/basic.py", line 1540, in <lambda>
    _value = lambda expr, result: value(expr)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/simplify/simplify.py", line 623, in <lambda>
    lambda x: x.func(*[simplify(i, **kwargs) for i in x.args]),
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/simplify/simplify.py", line 623, in <listcomp>
    lambda x: x.func(*[simplify(i, **kwargs) for i in x.args]),
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/simplify/simplify.py", line 645, in simplify
    expr1 = shorter(_e, _mexpand(_e).cancel())  # issue 6829
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/expr.py", line 3760, in cancel
    return cancel(self, *gens, **args)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/polys/polytools.py", line 6747, in cancel
    f = factor_terms(f, radical=True)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 1278, in factor_terms
    return do(expr)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 1268, in do
    p = gcd_terms(p,
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 1079, in gcd_terms
    cont, numer, denom = _gcd_terms(terms, isprimitive, fraction)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 945, in _gcd_terms
    terms = list(map(Term, [t for t in terms if t]))
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 842, in __init__
    numer = Factors(numer)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/exprtools.py", line 335, in __init__
    elif factors in (None, S.One):
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/numbers.py", line 2243, in __eq__
    return Rational.__eq__(self, other)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/numbers.py", line 1869, in __eq__
    other = _sympify(other)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/sympify.py", line 529, in _sympify
    return sympify(a, strict=True)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/sympify.py", line 384, in sympify
    return conv(a)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/containers.py", line 332, in <lambda>
    _sympy_converter[dict] = lambda d: Dict(*d.items())
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/containers.py", line 259, in __new__
    items = [Tuple(k, v) for k, v in args]
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/containers.py", line 259, in <listcomp>
    items = [Tuple(k, v) for k, v in args]
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/containers.py", line 55, in __new__
    obj = Basic.__new__(cls, *args)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/containers.py", line 54, in <genexpr>
    args = (sympify(arg) for arg in args)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/sympify.py", line 384, in sympify
    return conv(a)
  File "/Users/ezyang/miniconda3/lib/python3.8/site-packages/sympy/core/cache.py", line 70, in wrapper
    retval = cfunc(*args, **kwargs)
RecursionError: maximum recursion depth exceeded in comparison
```

on master 2eb826cdab1a4af50341fdbb470c6df518ecf1b8

I don't need this to actually give me perfect results, but I was hoping it wouldn't stack overflow lol. Maybe there's something wrong with my custom function definition? It's pretty trivial though.
