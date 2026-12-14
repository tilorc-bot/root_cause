# 12706: Support code printing and code generation of integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12706](https://github.com/sympy/sympy/issues/12706) |
| **State** | open |
| **Labels** | `codegen`, `printing` |
| **Opened** | 2017-06-02 |
| **Updated** | 2017-06-06 |

## Body

Currently, SymPy does not support any kind of code printing and code generation for Integral() objects. I haven't thought out the breadth of what that would entail but I'd like to open the issue and present one use case. I often write expressions for the objective function for optimization problems and would like them to be able to convert them to numerical functions for evaluation because the analytical computation for the integral is not possible. For example a least squares optimization integral might look like this:

![](http://quicklatex.com/cache3/0e/ql_48f39e45836cc363b4ed6074ba77ee0e_l3.png)

where x(t) and y(t) are arbitrary functions. The desired code printing (any of our supported languages) should look something like:

```pycon
>>> t, t0, tf = symbols('t, t_0, t_f')
>>> x = Function('x')(t)
>>> y = Function('y')(t)
>>> J = Integral((x - y)**2, (t, t0, tf))
>>> code = python_code(J, (x, y, t0, tf, dt))
>>> t_vals = np.arange(0, 10 + 0.1, 0.1)
>>> x = np.sin(t_vals)
>>> y = np.random.random(len(t_vals))
>>> print(code)
def func(x, y, t0, tf, dt):
    return scipy.integrate.trapz(y=(x - y)**2, dx=dt)
>>> eval(code)
>>> func(x, y, 0, 10, 0.1)
6.5232
```
There should, of course, be a default numerical integration routine and options to choose others.

@bjodah and @asmeurer, Is anything like this in plans for upgrades to code gen?
