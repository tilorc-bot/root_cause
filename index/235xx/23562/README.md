# 23562: In new version of sympy, dsolve does not give a solution when another derivative is involved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23562](https://github.com/sympy/sympy/issues/23562) |
| **State** | open |
| **Labels** | `simplify`, `solvers.dsolve` |
| **Opened** | 2022-05-31 |
| **Updated** | 2022-05-31 |

## Body

Hi, 
In `sympy 1.7.1`, this computation was giving the expected result:
``` python
import sympy as sp
x,y = sp.symbols('x y')
f = sp.Function('f')
g = sp.Function('g')
sp.dsolve(sp.diff(f(x),x)+g(y),f(x))
```
$f{\left(x \right)} = C_{1} - x g{\left(y \right)}$

```python
sp.dsolve(sp.diff(f(x),x)+sp.diff(g(y),y),f(x))
```
$f{\left(x \right)} = C_{1} - x \frac{d}{d y} g{\left(y \right)}$

But, when `sympy 1.10.1` is used, it raises an error for the second command:

```python
sp.dsolve(sp.diff(f(x),x)+sp.diff(g(y),y),f(x))
```
```python
----------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Input In [4], in <cell line: 1>()
----> 1 sp.dsolve(sp.diff(f(x),x)+sp.diff(g(y),y),f(x))

File ~/anaconda3/lib/python3.9/site-packages/sympy/solvers/ode/ode.py:640, in dsolve(eq, func, hint, simplify, ics, xi, eta, x0, n, **kwargs)
    637 else:
    638     # The key 'hint' stores the hint needed to be solved for.
    639     hint = hints['hint']
--> 640     return _helper_simplify(eq, hint, hints, simplify, ics=ics)

File ~/anaconda3/lib/python3.9/site-packages/sympy/solvers/ode/ode.py:669, in _helper_simplify(eq, hint, match, simplify, ics, **kwargs)
    664 if simplify:
    665     # odesimp() will attempt to integrate, if necessary, apply constantsimp(),
    666     # attempt to solve for func, and apply any other hint specific
    667     # simplifications
    668     if isinstance(solvefunc, SingleODESolver):
--> 669         sols = solvefunc.get_general_solution()
    670     else:
    671         sols = solvefunc(eq, func, order, match)

File ~/anaconda3/lib/python3.9/site-packages/sympy/solvers/ode/single.py:296, in SingleODESolver.get_general_solution(self, simplify)
    294     msg = "%s solver cannot solve:\n%s"
    295     raise ODEMatchError(msg % (self.hint, self.ode_problem.eq))
--> 296 return self._get_general_solution(simplify_flag=simplify)

File ~/anaconda3/lib/python3.9/site-packages/sympy/solvers/ode/single.py:2398, in NthLinearConstantCoeffUndeterminedCoefficients._get_general_solution(self, simplify_flag)
   2396 gsol = _solve_undetermined_coefficients(eq, f(x), order, self.r, self.trialset)
   2397 if simplify_flag:
-> 2398     gsol = _get_simplified_sol([gsol], f(x), collectterms)
   2399 return [gsol]

File ~/anaconda3/lib/python3.9/site-packages/sympy/solvers/ode/nonhomogeneous.py:271, in _get_simplified_sol(sol, func, collectterms)
    269 for i, reroot, imroot in collectterms:
    270     sol = collect(sol, x**i*exp(reroot*x)*sin(abs(imroot)*x))
--> 271     sol = collect(sol, x**i*exp(reroot*x)*cos(imroot*x))
    272 for i, reroot, imroot in collectterms:
    273     sol = collect(sol, x**i*exp(reroot*x))

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:175, in collect(expr, syms, func, evaluate, exact, distribute_order_term)
    173 reps = dict(zip(nonsyms, [Dummy(**assumptions(i)) for i in nonsyms]))
    174 syms = [reps.get(s, s) for s in syms]
--> 175 rv = collect(expr.subs(reps), syms,
    176     func=func, evaluate=evaluate, exact=exact,
    177     distribute_order_term=distribute_order_term)
    178 urep = {v: k for k, v in reps.items()}
    179 if not isinstance(rv, dict):

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:360, in collect(expr, syms, func, evaluate, exact, distribute_order_term)
    358 if expr.is_Add:
    359     o = expr.getO() or 0
--> 360     expr = expr.func(*[
    361             collect(a, syms, func, True, exact, distribute_order_term)
    362             for a in expr.args if a != o]) + o
    363 elif expr.is_Mul:
    364     return expr.func(*[
    365         collect(term, syms, func, True, exact, distribute_order_term)
    366         for term in expr.args])

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:361, in <listcomp>(.0)
    358 if expr.is_Add:
    359     o = expr.getO() or 0
    360     expr = expr.func(*[
--> 361             collect(a, syms, func, True, exact, distribute_order_term)
    362             for a in expr.args if a != o]) + o
    363 elif expr.is_Mul:
    364     return expr.func(*[
    365         collect(term, syms, func, True, exact, distribute_order_term)
    366         for term in expr.args])

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:364, in collect(expr, syms, func, evaluate, exact, distribute_order_term)
    360     expr = expr.func(*[
    361             collect(a, syms, func, True, exact, distribute_order_term)
    362             for a in expr.args if a != o]) + o
    363 elif expr.is_Mul:
--> 364     return expr.func(*[
    365         collect(term, syms, func, True, exact, distribute_order_term)
    366         for term in expr.args])
    367 elif expr.is_Pow:
    368     b = collect(
    369         expr.base, syms, func, True, exact, distribute_order_term)

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:365, in <listcomp>(.0)
    360     expr = expr.func(*[
    361             collect(a, syms, func, True, exact, distribute_order_term)
    362             for a in expr.args if a != o]) + o
    363 elif expr.is_Mul:
    364     return expr.func(*[
--> 365         collect(term, syms, func, True, exact, distribute_order_term)
    366         for term in expr.args])
    367 elif expr.is_Pow:
    368     b = collect(
    369         expr.base, syms, func, True, exact, distribute_order_term)

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:391, in collect(expr, syms, func, evaluate, exact, distribute_order_term)
    389 c, nc = product.args_cnc(split_1=False)
    390 args = list(ordered(c)) + nc
--> 391 terms = [parse_term(i) for i in args]
    392 small_first = True
    394 for symbol in syms:

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:391, in <listcomp>(.0)
    389 c, nc = product.args_cnc(split_1=False)
    390 args = list(ordered(c)) + nc
--> 391 terms = [parse_term(i) for i in args]
    392 small_first = True
    394 for symbol in syms:

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:281, in collect.<locals>.parse_term(expr)
    279         sexpr, rat_expo = exp(tail), coeff
    280 elif isinstance(expr, Derivative):
--> 281     sexpr, deriv = parse_derivative(expr)
    283 return sexpr, rat_expo, sym_expo, deriv

File ~/anaconda3/lib/python3.9/site-packages/sympy/simplify/radsimp.py:211, in collect.<locals>.parse_derivative(deriv)
    208 def parse_derivative(deriv):
    209     # scan derivatives tower in the input expression and return
    210     # underlying function and maximal differentiation order
--> 211     expr, sym, order = deriv.expr, deriv.variables[0], 1
    213     for s in deriv.variables[1:]:
    214         if s == sym:

File ~/anaconda3/lib/python3.9/site-packages/sympy/core/function.py:1664, in Derivative.variables(self)
   1662 for v, count in self.variable_count:
   1663     if not count.is_Integer:
-> 1664         raise TypeError(filldedent('''
   1665         Cannot give expansion for symbolic count. If you just
   1666         want a list of all variables of differentiation, use
   1667         _wrt_variables.'''))
   1668     rv.extend([v]*count)
   1669 return tuple(rv)

TypeError: 
Cannot give expansion for symbolic count. If you just want a list of
all variables of differentiation, use _wrt_variables.
```
It looks like previous versions of `sympy`  was working better in this case.
 
