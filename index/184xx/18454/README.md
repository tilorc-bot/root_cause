# 18454: dsolve hangs for linear differential equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18454](https://github.com/sympy/sympy/issues/18454) |
| **State** | open |
| **Labels** | `integrals`, `solvers.dsolve` |
| **Opened** | 2020-01-25 |
| **Updated** | 2020-02-24 |

## Body

> ```julia
> In [58]: eq = sin(2*x)* f(x).diff(x) -f(x)- tan(x)                                                                                   
> 
> In [59]: classify_ode(eq)                                                                                                         
> Out[59]: 
>('1st_exact', '1st_linear', 'Bernoulli', 'almost_linear', 'lie_group', '1st_exact_Integral', 
>  '1st_linear_Integral','Bernoulli_Integral', 'almost_linear_Integral')
> 
> In[60]: dsolve(eq)
>
> ```
Although `classify_ode(eq)` gives the correct answer but `dsolve` hangs for this equation.
