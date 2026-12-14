# 20488: KeyError: F3_     Can't solve a simple SIR model

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20488](https://github.com/sympy/sympy/issues/20488) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2020-11-25 |
| **Updated** | 2020-11-29 |

## Body

Good day,

I am trying to solve a simple SIR-model (https://en.wikipedia.org/wiki/Compartmental_models_in_epidemiology)
<img width="154" alt="Screenshot 2020-11-25 at 16 15 59" src="https://user-images.githubusercontent.com/16290397/100232561-90911280-2f39-11eb-9082-32f2444e72f1.png">
So here's my code:
```
from sympy import *
b, g, t, N = symbols('b g t N')

S, I, R = symbols('S I R', cls=Function)
eq1 = Eq(S(t).diff(t), -b*S(t)*I(t)/N)
eq2 = Eq(I(t).diff(t), b*S(t)*I(t)/N - g*I(t))
eq3 = Eq(R(t).diff(t), g*I(t))
eqs = [eq1, eq2, eq3]
dsolve(eqs, [S(t), I(t), R(t)])
```

However I am getting such an error:



`KeyError                                  Traceback (most recent call last)`
`<ipython-input-22-034eab75300e> in <module>`
      `7 eq3 = Eq(R(t).diff(t), g*I(t))`
     ` 8 eqs = [eq1, eq2, eq3]`
`----> 9 dsolve(eqs, [S(t), I(t), R(t)])`
``
`/Library/Frameworks/Python.framework/Versions/3.8/lib/python3.8/site-packages/sympy/solvers/ode/ode.py in dsolve(eq,` `func, hint, simplify, ics, xi, eta, x0, n, **kwargs)`
   ` 573     """`
    `574     if iterable(eq):`
`--> 575         match = classify_sysode(eq, func)`
   ` 576         eq = match['eq']`
   ` 577         order = match['order']`

`/Library/Frameworks/Python.framework/Versions/3.8/lib/python3.8/site-packages/sympy/solvers/ode/ode.py in` `classify_sysode(eq, funcs, **kwargs)`
   `1980             elif matching_hints['no_of_equation'] == 3:`
   `1981                 if order_eq == 1:`
`-> 1982                     type_of_equation = check_nonlinear_3eq_order1(eq, funcs, func_coef)`
   `1983                 else:`
   `1984                     type_of_equation = None`

`/Library/Frameworks/Python.framework/Versions/3.8/lib/python3.8/site-packages/sympy/solvers/ode/ode.py in` `check_nonlinear_3eq_order1(eq, func, func_coef)`
   `2338         r1.update(collect_const(r[F3]).match(b*F3))`
   `2339         if r1:`
`-> 2340             if eq[1].has(r1[F2]) and not eq[1].has(r1[F3]):`
   `2341                 r1[F2], r1[F3] = r1[F3], r1[F2]`
  ` 2342                 r1[c], r1[b] = -r1[b], -r1[c]`

`KeyError: F3_`
I am trying to get what am I doing wrong, I have also tried a simple system of equations, which have no physical meaning, just for the sake of test:
```
from sympy import *
t = symbols('t')
M, N = symbols('M N', cls=Function)
eq1 = Eq(M(t).diff(t), sin(M(t)) + 1)
eq2 = Eq(N(t).diff(t), M(t)*N(t) + 2**N(t))
eqs = [eq1, eq2]
dsolve(eqs, [M(t), N(t)])
```
And got:
`---------------------------------------------------------------------------`
`TypeError                                 Traceback (most recent call last)`
`<ipython-input-2-183d973a372d> in <module>`
      `5 eq2 = Eq(N(t).diff(t), M(t)*N(t) + 2**N(t))`
      `6 eqs = [eq1, eq2]`
`----> 7 dsolve(eqs, [M(t), N(t)])`
``
`/Library/Frameworks/Python.framework/Versions/3.8/lib/python3.8/site-packages/sympy/solvers/ode/ode.py in dsolve(eq,` `func, hint, simplify, ics, xi, eta, x0, n, **kwargs)`
    `606             else:`
    `607                 solvefunc = globals()['sysode_nonlinear_%(no_of_equation)seq_order%(order)s' % match]`
`--> 608             sols = solvefunc(match)`
    `609             if ics:`
    `610                 constants = Tuple(*sols).free_symbols - Tuple(*eq).free_symbols`
``
`/Library/Frameworks/Python.framework/Versions/3.8/lib/python3.8/site-packages/sympy/solvers/ode/ode.py in` `sysode_nonlinear_2eq_order1(match_)`
  ` 7795         sol = _nonlinear_2eq_order1_type2(x, y, t, eq)`
   `7796     elif match_['type_of_equation'] == 'type3':`
`-> 7797         sol = _nonlinear_2eq_order1_type3(x, y, t, eq)`
   `7798     elif match_['type_of_equation'] == 'type4':`
   `7799         sol = _nonlinear_2eq_order1_type4(x, y, t, eq)`

`/Library/Frameworks/Python.framework/Versions/3.8/lib/python3.8/site-packages/sympy/solvers/ode/ode.py in` `_nonlinear_2eq_order1_type3(x, y, t, eq)`
   `7921     if isinstance(sol2r, Expr):`
   `7922         sol2r = [sol2r]`
`-> 7923     for sol2s in sol2r:`
  ` 7924         sol1 = solve(Integral(1/F.subs(v(u), sol2s.rhs), u).doit() - t - C2, u)`
   `7925     sol = []`

`TypeError: 'Equality' object is not iterable`

What is wrong? What am I doing wrong?
