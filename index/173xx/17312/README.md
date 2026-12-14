# 17312: extending the amount of variables for pdsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17312](https://github.com/sympy/sympy/issues/17312) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-07-31 |
| **Updated** | 2019-08-05 |

## Body

Hi my name is Fernando, Iḿ working in the development of a PDE research that develops a new method for solving PDE of order Higher than 1 for an arbitrary amount of variables that can have an impact on how do we see physics along this equation giving analytical solutions instead of numerical ones that arise with Fourier Analisis, being at this moment in testing stage of the method.

for research reasons I could not go further with details until the publication is done but I have a Problem described as follows.

if you try to solve a PDE that has more than 2 variables, pop out the following error message

NotImplementedError                       Traceback (most recent call last)
<ipython-input-106-e7ca58e02b4a> in <module>()

----> 7 display(sp.pdsolve(ProcessedPDE[0],u))

/usr/local/lib/python3.6/dist-packages/sympy/solvers/pde.py in pdsolve(eq, func, hint, dict, solvefun, **kwargs)
    171     # See the docstring of _desolve for more details.
    172     hints = _desolve(eq, func=func, hint=hint, simplify=True,
--> 173                      type='pde', **kwargs)
    174     eq = hints.pop('eq', False)
    175     all_ = hints.pop('all', False)

/usr/local/lib/python3.6/dist-packages/sympy/solvers/deutils.py in _desolve(eq, func, hint, ics, simplify, **kwargs)
    203     if kwargs.get('classify', True):
    204         hints = classifier(eq, func, dict=True, ics=ics, xi=xi, eta=eta,
--> 205         n=terms, x0=x0, prep=prep)
    206 
    207     else:

/usr/local/lib/python3.6/dist-packages/sympy/solvers/pde.py in classify_pde(eq, func, dict, **kwargs)
    273 
    274     if func and len(func.args) != 2:
--> 275         raise NotImplementedError("Right now only partial "
    276             "differential equations of two variables are supported")
    277 

NotImplementedError: Right now only partial differential equations of two variables are supported

maybe there is a way to extend to an arbitrary amount of variables by some type cycle.

I started using Sympy about 4 months ago, therefore my experience is not long enough on the topic 

I have a patch but only would work with the heat(Diffusion) Eq, because under this method is very simple, but to other equations not necessarily goes as smooth at this example, that is why would be great to extend the power for the number of variables that support pdsolve.

I will really apreciated
