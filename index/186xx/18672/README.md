# 18672: Make the poly domains sympifiable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18672](https://github.com/sympy/sympy/issues/18672) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-02-17 |
| **Updated** | 2020-02-17 |

## Body

I think there is consensus that it would be good if the poly domains could be sympified and had a corresponding Basic representation. This would make it possible for Poly to have all Basic args with the domain included. Currently the args of Poly don't include the domain e.g.:
```julia
In [1]: Poly(x, x, domain='QQ')                                                                                                                
Out[1]: Poly(x, x, domain='QQ')

In [2]: Poly(x, x, domain='QQ').args                                                                                                           
Out[2]: (x, x)
```
This means that Poly instances do not properly satisfy the func-args invariant since
```julia
In [4]: p                                                                                                                                      
Out[4]: Poly(x, x, domain='QQ')

In [5]: p.func(*p.args)                                                                                                                        
Out[5]: Poly(x, x, domain='ZZ')

In [6]: p.func(*p.args) == p                                                                                                                   
Out[6]: False
```
Since the domain is not Basic it cannot be directly part of the args though.

One solution is to have Basic objects that correspond to the various non-basic domain objects and to make it so that sympify understands how to convert them. This would look something like
```julia
In [7]: sympify(ZZ) 
BasicIntegerRing
```

It's not clear to me though what the corresponding class hierarchy should be or what different domains should be exposed at the Basic level.

For example some of the domains are selected differently depending on `GROUND_TYPES` (whether gmpy is installed) so there is e.g. GMPYIntegerRing and PythonIntegerRing. Is that just an implementation detail? Should both of those correspond to the same Basic object?

It seems to me that what is needed is some singletons like
```
BasicIntegerRing
BasicRationalField
BasicRealField
BasicComplexField
```
Then there need to be non-Atom types like
```
BasicPolynomialRing
BasicAlgebraicField
```
After that I'm not sure what else would be needed...
