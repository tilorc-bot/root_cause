# 19124: Finding roots of Poly hangs when the domain has algebraically related generators

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19124](https://github.com/sympy/sympy/issues/19124) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-04-14 |
| **Updated** | 2020-04-20 |

## Body

This comes from https://github.com/sympy/sympy/pull/19122#issuecomment-613567685

The original problem is
```julia
In [6]: C1 = Symbol('C1')                                                                                                         

In [7]: eq = Eq(-3*log(x**(S(2)/3)*f(x)) + 3*log(3*x**(S(4)/3)*f(x)**2 + 1)/2, C1 + log(x))                                       

In [8]: solve(eq, f(x)) # hangs                                                                                                   
^C---------------------------------------------------------------------------
KeyboardInterrupt
```

Finding the roots of the following polynomial hangs. It doesn't seem to be possible to create the Poly directly so:
```julia
In [1]: C1 = Symbol('C1')                                                                                                         

In [2]: _X0 = Dummy('X0')                                                                                                         

In [3]: p1 = Poly((-x**6*exp(2*C1) + 27*x**4)*_X0**6, _X0)                                                                        

In [4]: p2 = Poly(27*x**(S(8)/3)*_X0**4 + 9*x**(S(4)/3)*_X0**2 + 1, _X0)                                                          

In [5]: p1                                                                                                                        
Out[5]: Poly((-x**6*exp(2*C1) + 27*x**4)*_X0**6, _X0, domain='ZZ[x,exp(C1)]')

In [6]: p2                                                                                                                        
Out[6]: Poly(27*x**(8/3)*_X0**4 + 9*x**(4/3)*_X0**2 + 1, _X0, domain='ZZ[x**(1/3)]')

In [7]: p3 = p1 + p2                                                                                                              

In [8]: p3                                                                                                                        
Out[8]: Poly((-x**6*exp(2*C1) + 27*x**4)*_X0**6 + 27*x**(8/3)*_X0**4 + 9*x**(4/3)*_X0**2 + 1, _X0, domain='ZZ[x,exp(C1),x**(1/3)]')

In [9]: roots(p3)  # hangs
```
Following in the debugger this seems to be creating enormous polynomials internally.

This is to do with the domain of the poly somehow because in domain EX it returns {}:
```julia
In [11]: roots(Poly(p3.as_expr(), _X0))                                                                                           
Out[11]: {}
```
Maybe the problem is that the domain has algebraically related generators (`x` and `x**(1/3)`).

It should be fairly trivial to solve this polynomial because it is of degree 6 but has only even powers so can be reduced to a cubic:
```julia
In [12]: roots(p3.subs(_X0**2, z), z)  # returns quickly but complicated output
```
