# 21868: possible error in matching an expression with wild parameter

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21868](https://github.com/sympy/sympy/issues/21868) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-08-13 |
| **Updated** | 2021-08-14 |

## Body

I want to check if an expression has a specific structure und find the parameters within the structure. 

Example:

    import sympy as sym

    v = sym.Symbol('v',integer=True)
    
    p0 = sym.Wild('p0', exclude=[v, 0] ) 
    p1 = sym.Wild('p1', exclude=[v, 0] ) 
    p2 = sym.Wild('p2', exclude=[v, 0] ) 
    p3 = sym.Wild('p3', exclude=[v] ) 
    p4 = sym.Wild('p4',properties=[lambda pp: pp==-1 or pp==1])

    x=(1 - sym.exp(21*sym.I))/(1*(1 - sym.exp(3*sym.I)*sym.exp(-2*sym.I*sym.pi*v/7)))/2

    s=x.match( p0 / ( p1 - p2 * sym.exp( p4 * sym.I * 2 * sym.pi * v / 7 + p3 ) )  ) 
    print("Match ",s)
    print("Number of args",len(x.args))

So there is no match, although the structure is right. Moving the last /2 at a different place 

    x=(1 - sym.exp(21*sym.I))/(2*(1 - sym.exp(3*sym.I)*sym.exp(-2*sym.I*sym.pi*v/7)))

will give a match. 

I was looking at x.args each time and the very first x had 3 arguments, the latter only 2, but putting an additional /2 at the end of x, leading to 3 arguments again is working. 

    x=(1 - sym.exp(21*sym.I))/(2*(1 - sym.exp(3*sym.I)*sym.exp(-2*sym.I*sym.pi*v/7)))/2

Any ideas whats going on here, or how to find out why the matching is sometimes not recognized?
thanks

