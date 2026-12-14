# 15471: Computable integral hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15471](https://github.com/sympy/sympy/issues/15471) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-11-09 |
| **Updated** | 2018-11-14 |

## Body

The following integral hangs (or at least takes a long time):
```julia
In [58]: expr = log(x)*cos(log(x))/x**(S(3)/4)

In [59]: expr
Out[59]: 
log(x)⋅cos(log(x))
──────────────────
        3/4       
       x          

In [60]: integrate(expr)
```

Wolfram gives this answer which Sympy confirms by differentiation:
```julia
In [62]: anti = 4*x**(S(1)/4)*((17*log(x) + 60)*cos(log(x)) + (68*log(x) - 32)*sin(log(x)))/289

In [63]: anti
Out[63]: 
  4 ___                                                              
4⋅╲╱ x ⋅((17⋅log(x) + 60)⋅cos(log(x)) + (68⋅log(x) - 32)⋅sin(log(x)))
─────────────────────────────────────────────────────────────────────
                                 289                                 

In [64]: simplify(anti.diff(x))
Out[64]: 
log(x)⋅cos(log(x))
──────────────────
        3/4       
       x
```

This integral arises from
```julia
In [65]: eq = 2*x**2*diff(f(x), x, 2) + 3*x*diff(f(x), x) + 1*f(x) + 3*log(x)

In [66]: eq
Out[66]: 
       2                                       
   2  d              d                         
2⋅x ⋅───(f(x)) + 3⋅x⋅──(f(x)) + f(x) + 3⋅log(x)
       2             dx                        
     dx                                        

In [67]: dsolve(eq, f(x), hint='nth_linear_euler_eq_nonhomogeneous_variation_of_parameters')
```
