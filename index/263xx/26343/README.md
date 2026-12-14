# 26343:  TypeError: Invalid NaN Comparison using dsolve for ODE  with ics={v(0) : 0}

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26343](https://github.com/sympy/sympy/issues/26343) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-10 |
| **Updated** | 2024-03-13 |

## Body

I am trying solve the ODE $m \frac{dv(t)}{dt} = mg - c v(t)^2$ for $v(t)$ using `dsolve` with initial conditions $v(0) = 0$. `dsolve`works fine and returns the solution below when no initial conditions are specified or when $v(0) > 0$. 
$\displaystyle v{\left(t \right)} = \frac{\sqrt{g} \sqrt{m}}{\sqrt{c} \tanh{\left(\frac{\sqrt{c} \sqrt{g} \left(t - \frac{\log{\left(e^{C_{1} m} \right)}}{2}\right)}{\sqrt{m}} \right)}}$


However, I get `Invalid NaN comparison` when I set initial conditions to $v(0) = 0$. 
The code used on conda 24.1.2, Python 3.11.7, simpy 1.12, Windows 11:
```
t, m, g , c= smp.symbols('t m g c')
v = smp.Function('v')

diff_eq = smp.Eq(m * v(t).diff(t), m * g - c * v(t)**2  )
sol = smp.dsolve(diff_eq, v(t), ics={v(0) : 0})
```


Error recieved:

```
Exception has occurred: TypeError       (note: full exception trace is shown but execution is paused at: _run_module_as_main)
Invalid NaN comparison
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\core\relational.py", line 824, in __new__
    raise TypeError("Invalid NaN comparison")
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\core\expr.py", line 376, in __lt__
    return StrictLessThan(self, other)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\core\decorators.py", line 236, in _func
    return func(self, other)
           ^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\solvers.py", line 360, in checksol
    return (abs(val.n(18).n(12, chop=True)) < 1e-9) is S.true
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\solvers.py", line 1715, in <listcomp>
    checksol(f_num, r, **flags) is not False]
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\solvers.py", line 1714, in _solve
    result = [r for r in result if
             ^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\solvers.py", line 2606, in _vsolve
    return [i[s] for i in _solve(e, s, **flags)]
                          ^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\solvers.py", line 1374, in _solve
    soln = _vsolve(m, symbol, **flags)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\solvers.py", line 2606, in _vsolve
    return [i[s] for i in _solve(e, s, **flags)]
                          ^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\solvers.py", line 1934, in _solve_system
    soln = _vsolve(eq2, s, **flags)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\solvers.py", line 1147, in solve
    linear, solution = _solve_system(f, symbols, **flags)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\ode\ode.py", line 793, in solve_ics
    solved_constants = solve(subs_sols, constants, dict=True)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\ode\ode.py", line 695, in _helper_simplify
    solved_constants = solve_ics([rv], [r['func']], cons(rv), ics)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\aziza\anaconda3\Lib\site-packages\sympy\solvers\ode\ode.py", line 640, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
```
