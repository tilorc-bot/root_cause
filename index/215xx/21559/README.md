# 21559: Integration error with Heaviside function and positive variable.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21559](https://github.com/sympy/sympy/issues/21559) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2021-06-01 |
| **Updated** | 2026-09-05 |

## Body

I believe I have found a bug integrating expressions involving the Heaviside function when the `positive=True` flag is set on the bounds of integration. Below is my attempt at a minimal example. The expressions `F` and `G` are identical except for the parameters `x0` and `x1` which differ only in that `x1` has the `positive=True` property set. For clarity, I have set plotted both expressions as functions of `x` using the substitution `x1=x0=1` and they are clearly different. 

```
import matplotlib.pyplot as plt
import sympy as sym
sym.SYMPY_DEBUG = True
my_modules = [{'Heaviside': lambda x: np.heaviside(x,0.5)}, 'numpy']
import numpy as np

x, y = sym.symbols('x y', real=True)
x0 = sym.symbols('x0', real=True)
x1 = sym.symbols('x1', real=True, positive=True)
expr = sym.Heaviside(x-y)*sym.exp(y-x)
F = sym.integrate(expr, (y,-x0, 0))
G = sym.integrate(expr, (y,-x1, 0))

display(F)
display(G)

my_modules = [{'Heaviside': lambda x: np.heaviside(x,0.5)}, 'numpy']
Fnum = sym.lambdify(x, F.subs(x0,1), modules=my_modules)
Gnum = sym.lambdify(x, G.subs(x1,1), modules=my_modules)
plt.figure(figsize=(10,8))
xs = np.linspace(-2,2,201)
plt.plot(xs, Fnum(xs), 'b-')
plt.plot(xs, Gnum(xs), 'm-')
plt.ylim(-.1, 1.1)
plt.show()
```

![image](https://user-images.githubusercontent.com/13955364/120359798-52e4bc00-c2c5-11eb-90a7-457846b0fcd8.png)

The debug messages are as follows
```
Trying to compute the indefinite integral of exp(-x + y)*Heaviside(x - y) wrt y
Trying to compute the indefinite integral of exp(y)*Heaviside(-y) wrt y
List of Alternative Rules
Rule 1: <function rewrites_rule at 0x7fdb41ba0378>
Rule 2: <function substitution_rule at 0x7fdb41b7fb70>
substituted: exp(-x + y), u: -x + y, u_var: _u
List of Substitution Rules
Rule 1: ExpRule(base=E, exp=_u, context=exp(_u), symbol=_u)
Rule 3: <function condition.<locals>.conditioned_rl at 0x7fdb3ede6378>
Rule 4: <function condition.<locals>.conditioned_rl at 0x7fdb3ede6ae8>
Rule 5: <function condition.<locals>.conditioned_rl at 0x7fdb3ede69d8>
Rule 6: <function condition.<locals>.conditioned_rl at 0x7fdb3ede68c8>
Rule 7: <function trig_powers_products_rule at 0x7fdb41b7f9d8>
Rule 8: <function rewriter.<locals>._rewriter at 0x7fdb41ba0268>
Integral: exp(-x + y) is rewritten with <function <lambda> at 0x7fdb41ba01e0> on symbol: y
Trying to compute the indefinite integral of exp(_Dummy_279 - x)*Heaviside(-_Dummy_279 + x) wrt _Dummy_279
Trying recursive Mellin transform method.
Integrating _Dummy_279**(_s - 1)*exp(_Dummy_279 - x)*Heaviside(-_Dummy_279 + x)
Recursive Mellin transform failed.
Trying to compute the indefinite integral of exp(_Dummy_279) wrt _Dummy_279
 could rewrite: (1, 1, [(1, 0, meijerg(((), ()), ((0,), ()), _Dummy_279*exp_polar(-I*pi)))], True)
```

I am fairly certain that the `F` expression is correctly evaluated and the `G` expression is incorrect for negative values of `x`.


