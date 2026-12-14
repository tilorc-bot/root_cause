# 29140: Problem with solve function while trying to solve system of equations.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29140](https://github.com/sympy/sympy/issues/29140) |
| **State** | open |
| **Labels** | `solvers`, `solvers.nsolve` |
| **Opened** | 2026-02-11 |
| **Updated** | 2026-02-13 |

## Body

Hello

I have followed step by step the how-to-guide from ([here](https://docs.sympy.org/latest/guides/solving/solve-system-of-equations-algebraically.html)) on how to use solve() function in Sympy.

I have created these few lines of code:

`from sympy import Symbol, solve

Ccat = 0.0045
CNaOH = 0.125


Kacat1 = 10.0**(-9.45)
Kacat2 = 10.0**(-12.8)
KbNaOH = 1.0
Kw = 10.0**(-14.0)

H = Symbol('H')
catOHOH = Symbol('catOHOH')
catOHO = Symbol('catOHO')
catOO = Symbol('catOO')
NaOH = Symbol('NaOH')
Na = Symbol('Na')
OH = Symbol('OH')

equation = [Kacat1 - (H * catOHO / catOHOH),
Kacat2 - (H * catOO / catOHO),
KbNaOH - (OH * Na / NaOH),
Kw - (H * OH),
Na + H - (OH + catOHO + 2.0 * catOO),
Ccat - (catOHOH + catOHO + catOO),
CNaOH - (NaOH + Na)]

sol = solve(equation, [H, catOHOH, catOHO, catOO, NaOH, Na, OH], dict=True)


print(sol)`

Unfortunately it returns on print function an empty list:

`[]

Process finished with exit code 0`

I have solved system of equations like this before with no problem so, I'm not sure why it's failing. When I try to use nsolve, it errors out:

`from sympy import Symbol, nsolve

Ccat = 0.0045
CNaOH = 0.125


Kacat1 = 10.0**(-9.45)
Kacat2 = 10.0**(-12.8)
KbNaOH = 1.0
Kw = 10.0**(-14.0)

H = Symbol('H')
catOHOH = Symbol('catOHOH')
catOHO = Symbol('catOHO')
catOO = Symbol('catOO')
NaOH = Symbol('NaOH')
Na = Symbol('Na')
OH = Symbol('OH')

equation = [Kacat1 - (H * catOHO / catOHOH),
Kacat2 - (H * catOO / catOHO),
KbNaOH - (OH * Na / NaOH),
Kw - (H * OH),
Na + H - (OH + catOHO + 2.0 * catOO),
Ccat - (catOHOH + catOHO + catOO),
CNaOH - (NaOH + Na)]

sol = nsolve(equation, [H, catOHOH, catOHO, catOO, NaOH, Na, OH], [10.0**(-13.0),0.0001, 0.0001, 0.0001, 0.0001, 0.1, 0.1])


print(sol)`

response:

`Traceback (most recent call last):
  File "C:\Users\..file.py", line 28, in <module>
    sol = nsolve(equation, [H, catOHOH, catOHO, catOO, NaOH, Na, OH], [10.0**(-13.0),0.0001, 0.0001, 0.0001, 0.0001, 0.1, 0.1])
  File "C:\Users\..Lib\site-packages\sympy\utilities\decorator.py", line 93, in func_wrapper
    return func(*args, **kwargs)
  File "C:\Users\..Lib\site-packages\sympy\solvers\solvers.py", line 3100, in nsolve
    x = findroot(f, x0, J=J, **kwargs)
  File "C:\Users\..Lib\site-packages\mpmath\calculus\optimization.py", line 985, in findroot
    raise ValueError('Could not find root within given tolerance. '
    ...<2 lines>...
                     % (norm(f(*xl))**2, tol))
ValueError: Could not find root within given tolerance. (0.0000133026543370190319463 > 2.16840434497100886801e-19)
Try another starting point or tweak arguments.

Process finished with exit code 1
`

I hope this is enough information.Thank you for the good work that you people are doing for this project.
