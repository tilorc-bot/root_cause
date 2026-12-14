# 9673: solve([k + m, k + m*exp(-6.28*k)], [k, m]) hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9673](https://github.com/sympy/sympy/issues/9673) |
| **State** | open |
| **Labels** | `simplify`, `solvers.solve` |
| **Opened** | 2015-07-13 |
| **Updated** | 2019-03-21 |

## Body

As reported on the mailing list https://groups.google.com/forum/#!topic/sympy/q-PFfax0YmU.

Here is what happens when keyboard interrupting

```
In [17]: solution2= solve([k + m*exp(-k*0), k + m*exp(-k*6.28)],[k,m])
^C---------------------------------------------------------------------------
KeyboardInterrupt                         Traceback (most recent call last)
<ipython-input-17-ad4d0c7c0b30> in <module>()
----> 1 solution2= solve([k + m*exp(-k*0), k + m*exp(-k*6.28)],[k,m])

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in solve(f, *symbols, **flags)
   1034         solution = _solve(f[0], *symbols, **flags)
   1035     else:
-> 1036         solution = _solve_system(f, symbols, **flags)
   1037
   1038     #

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in _solve_system(exprs, symbols, **flags)
   1773                 for s in ok_syms:
   1774                     try:
-> 1775                         soln = _solve(eq2, s, **flags)
   1776                     except NotImplementedError:
   1777                         continue

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in _solve(f, *symbols, **flags)
   1589         flags.pop('tsolve', None)  # allow tsolve to be used on next pass
   1590         try:
-> 1591             soln = _tsolve(f_num, symbol, **flags)
   1592             if soln is not None:
   1593                 result = soln

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in _tsolve(eq, sym, **flags)
   2468             f = factor(powdenest(lhs - rhs))
   2469             if f.is_Mul:
-> 2470                 return _solve(f, sym, **flags)
   2471             if rhs:
   2472                 f = logcombine(lhs, force=flags.get('force', True))

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in _solve(f, *symbols, **flags)
   1311         result = set()
   1312         for m in f.args:
-> 1313             soln = _solve(m, symbol, **flags)
   1314             result.update(set(soln))
   1315         result = list(result)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py in _solve(f, *symbols, **flags)
   1600
   1601     if flags.get('simplify', True):
-> 1602         result = list(map(simplify, result))
   1603         # we just simplified the solution so we now set the flag to
   1604         # False so the simplification doesn't happen again in checksol()

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/simplify.py in simplify(expr, ratio, measure, fu)
    501                     str(terms), str(symbol))
    502                 )
--> 503
    504             result = parse_expression(terms, symbol)
    505

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/functions/elementary/exponential.py in _eval_simplify(self, ratio, measure)
    609         if (len(self.args) == 2):
    610             return simplify(self.func(*self.args), ratio=ratio, measure=measure)
--> 611         expr = self.func(simplify(self.args[0], ratio=ratio, measure=measure))
    612         expr = expand_log(expr, deep=True)
    613         return min([expr, self], key=measure)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/simplify.py in simplify(expr, ratio, measure, fu)
    554     Examples
    555     ========
--> 556
    557     >>> from sympy.simplify import rcollect
    558     >>> from sympy.abc import x, y

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/trigsimp.py in trigsimp(expr, **opts)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/trigsimp.py in <lambda>(x)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/trigsimp.py in futrig(e, **kwargs)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/simplify.py in bottom_up(rv, F, atoms, nonbasic)
    916             c, d, allsol = _ratsimpmodprime(c, d, allsol, N - steps, D)
    917
--> 918         return c, d, allsol
    919
    920     # preprocessing. this improves performance a bit when deg(num)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/trigsimp.py in <lambda>(x)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/trigsimp.py in _futrig(e, **kwargs)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/strategies/core.py in minrule(expr)
    115     objective = kwargs.get('objective', identity)
    116     def minrule(expr):
--> 117         return min([rule(expr) for rule in rules], key=objective)
    118     return minrule

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/strategies/core.py in <listcomp>(.0)
    115     objective = kwargs.get('objective', identity)
    116     def minrule(expr):
--> 117         return min([rule(expr) for rule in rules], key=objective)
    118     return minrule

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/strategies/core.py in chain_rl(expr)
     42     def chain_rl(expr):
     43         for rule in rules:
---> 44             expr = rule(expr)
     45         return expr
     46     return chain_rl

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/strategies/core.py in minrule(expr)
    115     objective = kwargs.get('objective', identity)
    116     def minrule(expr):
--> 117         return min([rule(expr) for rule in rules], key=objective)
    118     return minrule

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/strategies/core.py in <listcomp>(.0)
    115     objective = kwargs.get('objective', identity)
    116     def minrule(expr):
--> 117         return min([rule(expr) for rule in rules], key=objective)
    118     return minrule

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/trigsimp.py in <lambda>(x)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/simplify/trigsimp.py in _eapply(func, e, cond)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py in _mexpand(expr, recursive)
   2006
   2007 # These are simple wrappers around single hints.
-> 2008
   2009
   2010 def expand_mul(expr, deep=True):

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py in expand_multinomial(expr, deep)
   2048     Wrapper around expand that only uses the log hint.  See the expand
   2049     docstring for more information.
-> 2050
   2051     Examples
   2052     ========

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py in expand(self, deep, modulus, power_base, power_exp, mul, log, multinomial, basic, **hints)
   2914                 hint = '_eval_expand_' + hint
   2915                 expr, hit = Expr._expand_hint(expr, hint, deep=deep, **hints)
-> 2916
   2917         while True:
   2918             was = expr

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py in _expand_hint(expr, hint, deep, **hints)
   2847             for arg in expr.args:
   2848                 arg, arghit = Expr._expand_hint(arg, hint, **hints)
-> 2849                 hit |= arghit
   2850                 sargs.append(arg)
   2851

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py in _expand_hint(expr, hint, deep, **hints)
   2855         if hasattr(expr, hint):
   2856             newexpr = getattr(expr, hint)(**hints)
-> 2857             if newexpr != expr:
   2858                 return (newexpr, True)
   2859

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/power.py in _eval_expand_multinomial(self, **hints)
    845                 from sympy import multinomial_coefficients
    846                 from sympy.polys.polyutils import basic_from_dict
--> 847                 expansion_dict = multinomial_coefficients(len(p), n)
    848                 # in our example: {(3, 0): 1, (1, 2): 3, (0, 3): 1, (2, 1): 3}
    849                 # and now construct the expression.

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/ntheory/multinomial.py in multinomial_coefficients(m, n)
    172             if t[k]:
    173                 t[k] -= 1
--> 174                 v += r[tuple(t)]
    175                 t[k] += 1
    176         t[0] -= 1

KeyboardInterrupt:
```

So it is another instance of fu doing way too much and being really slow (I wonder if the expression even has trig functions in it). 

