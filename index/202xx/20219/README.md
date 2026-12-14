# 20219: Support calculating the density for the ratio of arbitrary uniform random variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20219](https://github.com/sympy/sympy/issues/20219) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-10-07 |
| **Updated** | 2020-10-08 |

## Body

Have Sympy support calculating the density for the ratio of uniform random variables of an arbitrary range (not just [0, 1]).

Currently, this can't be done in SymPy:

```
In [74]: u1=Uniform('U1',S("0.02",rational=True),S("0.03",rational=True))

In [75]: u2=Uniform('U2',S("0.34",rational=True),S("0.35",rational=True))

In [76]: density(u1/u2)(z)

TypeError: 'NegativeInfinity' object cannot be interpreted as an integer
```

However, in the case of the two random variables above (and others with positive ranges), the density function is bounded and has a finite support, so there ought to be little problem in calculating the density.  Moreover, as I can tell via simulations, the density appears to be divided into three pieces, delimited by the ratios of the endpoints (e.g., 0.02/0.34, etc.)  However, although [ratio distributions](https://mathworld.wolfram.com/RatioDistribution.html) and the [special case of ratio of Uniform(0, 1)](https://mathworld.wolfram.com/UniformRatioDistribution.html) are discussed in MathWorld, I am not aware of any article or paper that gives a closed form for the ratio of uniform random variables with arbitrary endpoints.

Even specifying the ratio distribution "manually" does not lead to a closed form as desired:

```
In [48]: def uniratio2(a,b,c,d,x,y,u):
    ...:    jointdens=Piecewise( \
    ...:       (1, And(And(x>=a, x<=b),And(y>=c, y<=d))),
    ...:       (0, True))
    ...:    return integrate(integrate(jointdens,(y,0,u*x)),(x,0,oo))
    ...: 

In [49]: uniratio2(S("0.01",rational=True),S("0.02",rational=True),S("0.34",rational=True),S("0.35",rational=True),x,y,z)
Out[49]: 
∞                                                                  
⌠                                                                  
⎮ ⎧                                   17                           
⎮ ⎪   1/100     for x ≥ 1/100 ∧ x⋅z ≥ ── ∧ x⋅z ≥ 7/20 ∧ x ≤ 1/50   
⎮ ⎪                                   50                           
⎮ ⎪                                                                
⎮ ⎪       17                                17                     
⎮ ⎨ x⋅z - ──          for x ≥ 1/100 ∧ x⋅z ≥ ── ∧ x ≤ 1/50        dx
⎮ ⎪       50                                50                     
⎮ ⎪                                                                
⎮ ⎪-x⋅z + 7/20       for x ≥ 1/100 ∧ x⋅z ≥ 7/20 ∧ x ≤ 1/50         
⎮ ⎪                                                                
⎮ ⎩     0                          otherwise                       
⌡                                                                  
0                                                                  

In [50]: def uniratio(a,b,c,d,x,u):
    ...:    jointdens=Piecewise( \
    ...:       (1, And(And(x>=a, x<=b),And(u*x>=c, u*x<=d))),
    ...:       (0, True))
    ...:    return integrate(x*jointdens,(x,0,oo)) - integrate(x*jointdens,(x,-oo,0))
    ...: 

In [51]: uniratio(S("0.01",rational=True),S("0.02",rational=True),S("0.34",rational=True),S("0.35",rational=True),x,y)
Out[51]: 
  0                                                            ∞                                 
  ⌠                                                            ⌠                                 
  ⎮  ⎧                         17                              ⎮ ⎧                         17    
  ⎮  ⎪x  for x ≥ 1/100 ∧ x⋅y ≥ ── ∧ x ≤ 1/50 ∧ x⋅y ≤ 7/20      ⎮ ⎪x  for x ≥ 1/100 ∧ x⋅y ≥ ── ∧ x
- ⎮  ⎨                         50                         dx + ⎮ ⎨                         50    
  ⎮  ⎪                                                         ⎮ ⎪                               
  ⎮  ⎩0                     otherwise                          ⎮ ⎩0                     otherwise
  ⌡                                                            ⌡                                 
  -∞                                                           0                                 

                       
                       
                       
 ≤ 1/50 ∧ x⋅y ≤ 7/20   
                     dx
                       
                       
                       
```

For reference, `u1` and `u2` have the following densities:

```
In [78]: density(u1)(z)
Out[78]: 
⎧100  for z ≥ 1/50 ∧ z ≤ 3/100
⎨                             
⎩ 0          otherwise        

In [79]: density(u2)(z)
Out[79]: 
⎧             17           
⎪100  for z ≥ ── ∧ z ≤ 7/20
⎨             50           
⎪                          
⎩ 0         otherwise      
```


