# 24855: Issue on lambdify function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24855](https://github.com/sympy/sympy/issues/24855) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-03-05 |
| **Updated** | 2026-11-17 |

## Body

Hello,

I have a function that I try to lambdify using numpy and for some reason, it doesn't work.
I don't know if I'm doing something wrong, so I'll just post the code.

One thing to note is that the lambdified function works if I pass a single value as a parameter. But if I pass a numpy array, I get the following message:

> ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()

I can pass the lambdify function to numpy.vectorize and it works. That said, the performance is not great.

Thanks,

Nicolas

## Versions:
python version: 3.10.9
sympy version: 1.11.1
numpy version: 1.22.4

## Code to reproduce

```python
import sympy as sp
import numpy as np

t = sp.Symbol('t')
x = sp.Symbol('x')
P = sp.Function('P')
Ppanel = sp.Symbol('P_panel') # max power of panels
Ppanel_num = 60000 # 60kW per panel

prod_power = sp.Eq(P(t),sp.Piecewise(
    (t/5000*Ppanel,t <= 5000),
    (Ppanel, t <= 17500),
    ((22500-t)/5000 * Ppanel, t <= 22500),
    (0,True)
))

prod_energy = prod_power.integrate((t,0,x))
lambda_prod_energy = sp.lambdify(
    x, prod_energy.rhs.subs(Ppanel, Ppanel_num), 
    'numpy',
    cse=False
)

# This works
lambda_prod_energy(42)

# this doesn't work
tick_range = np.arange(0,25000)
lambda_prod_energy(tick_range)

# that works but with poor performance
np.vectorize(lambda_prod_energy)(tick_range)
```
