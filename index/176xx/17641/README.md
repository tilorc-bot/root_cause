# 17641: parse_expr() fails when expression implicitly depends on an implemented function.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17641](https://github.com/sympy/sympy/issues/17641) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2019-09-23 |
| **Updated** | 2019-09-24 |

## Body

Hi,

as the title says, it seems to me that there is an important unconsidered case in the `parse_expr` implementation. When an expression implicitly depends on an `implemented_function`, sympy fails with `ValueError: object arrays are not supported` message. Actually, this error comes from scipy interpolation routine, but it should be catched by sympy, as suggested and implemented in [this](https://github.com/sympy/sympy/issues/10810) issue. 

Please, check out the really simple minimal working example that follows where I show that the last `parse_expr` call fails with the previously described error:

```python
from sympy import Symbol, lambdify
from scipy.interpolate import interp1d
from sympy.parsing.sympy_parser import parse_expr
from sympy.utilities.lambdify import implemented_function

# independent variable or symbol
t = Symbol('t')

# this dictionary holds all the defined functions used for parsing
func_dict = {}

name = 'f'
expr = parse_expr('t ** 2 + sqrt(t)', local_dict=func_dict) # works as expected!
print(expr)
f_lam = lambdify(t, expr, [func_dict, 'sympy'])
# f_imp = implemented_function(name, f_lam)
func_dict.update({name: f_lam})
# func_dict.update({name: f_imp}) 

name = 'g'
expr = parse_expr('f(t) + cos(t)', local_dict=func_dict) # works as expected!
print(expr)
f_lam = lambdify(t, expr, [func_dict, 'sympy'])
# f_imp = implemented_function(name, f_lam)
func_dict.update({name: f_lam})
# func_dict.update({name: f_imp})

# define an implemented function kappa(t) by means of a scipy interpolator 
name = 'kappa'
xdata = [0, 1, 2, 3, 4, 5]
fdata = [0, 1, 2, 3, 4, 5]
interpolant = interp1d(xdata, fdata, kind='linear')
f_imp = implemented_function(name, interpolant)
# f_lam = lambdify(t, f_imp(t))
print(f_imp(t - 2.)) # works as expected!
func_dict.update({name: f_imp}) # must be f_imp

name = 'h'
expr = parse_expr('f(t) + kappa(t)', local_dict=func_dict) # works as expected!
print(expr)
f_lam = lambdify(t, expr, [func_dict, 'sympy'])
# f_imp = implemented_function(name, f_lam)
func_dict.update({name: f_lam})
# func_dict.update({name: f_imp}) 

name = 's'
expr = parse_expr('h(t) + cos(t)', local_dict=func_dict) # does not work!
print(expr)
f_lam = lambdify(t, expr, [func_dict, 'sympy'])
# f_imp = implemented_function(name, f_lam)
func_dict.update({name: f_lam})
# func_dict.update({name: f_imp})
```

So, I do not get any errors when I parse an expression that explicitly depends on `kappa(t)` (check `h(t)` case), while I get an error when the expression depends implicitly on `kappa(t)` (check `s(t)` case). 
