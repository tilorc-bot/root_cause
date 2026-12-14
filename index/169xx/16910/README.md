# 16910: KeyError in dsolve matching system of 1st order nonlinear ODEs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16910](https://github.com/sympy/sympy/issues/16910) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2019-05-27 |
| **Updated** | 2020-06-08 |

## Body

This example comes from stackoverflow:
https://stackoverflow.com/questions/16909779/any-way-to-solve-a-system-of-coupled-differential-equations-in-python

The system of ODEs is
```
v11, v22, v12 = symbols('v11, v22, v12', cls=Function)
t = Symbol('t')
eq1 = Eq(v11(t).diff(t), -12*v12(t)**2)
eq2 = Eq(v22(t).diff(t), +12*v12(t)**2)
eq3 = Eq(v12(t).diff(t), 6*v11(t)*v12(t) - 6*v12(t)*v22(t) -36*v12(t))
dsolve([eq1, eq2, eq3], [v11(t), v22(t), v12(t)])
```
and the result:
```
Traceback (most recent call last):
  File "j.py", line 7, in <module>
    dsolve([eq1, eq2, eq3], [v11(t), v22(t), v12(t)])
  File "/Users/enojb/current/sympy/sympy/sympy/solvers/ode.py", line 595, in dsolve
    match = classify_sysode(eq, func)
  File "/Users/enojb/current/sympy/sympy/sympy/solvers/ode.py", line 1657, in classify_sysode
    type_of_equation = check_nonlinear_3eq_order1(eq, funcs, func_coef)
  File "/Users/enojb/current/sympy/sympy/sympy/solvers/ode.py", line 2015, in check_nonlinear_3eq_order1
    if eq[1].has(r1[F2]) and not eq[1].has(r1[F3]):
KeyError: F3_
```

Working on this a bit I get another error:
```
In [29]: repr([eq1, eq33])                                                                                                        
Out[29]: '[Eq(Derivative(v11(t), t), -12*v12(t)**2), Eq(Derivative(v12(t), t), -6*(C - 2*v11(t) + 6)*v12(t))]'

In [30]: dsolve([eq1, eq33], [v11(t), v12(t)])                                                                                    
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-30-6c88cb48f966> in <module>
----> 1 dsolve([eq1, eq33], [v11(t), v12(t)])

~/current/sympy/sympy/sympy/solvers/ode.py in dsolve(eq, func, hint, simplify, ics, xi, eta, x0, n, **kwargs)
    593     """
    594     if iterable(eq):
--> 595         match = classify_sysode(eq, func)
    596         eq = match['eq']
    597         order = match['order']

~/current/sympy/sympy/sympy/solvers/ode.py in classify_sysode(eq, funcs, **kwargs)
   1650             if matching_hints['no_of_equation'] == 2:
   1651                 if order_eq == 1:
-> 1652                     type_of_equation = check_nonlinear_2eq_order1(eq, funcs, func_coef)
   1653                 else:
   1654                     type_of_equation = None

~/current/sympy/sympy/sympy/solvers/ode.py in check_nonlinear_2eq_order1(eq, func, func_coef)
   1957     num, den = (
   1958         (r1[f].subs(x(t),u).subs(y(t),v))/
-> 1959         (r2[g].subs(x(t),u).subs(y(t),v))).as_numer_denom()
   1960     R1 = num.match(f1*g1)
   1961     R2 = den.match(f2*g2)

TypeError: 'NoneType' object is not subscriptable
```


