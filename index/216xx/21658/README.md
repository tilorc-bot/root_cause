# 21658: Replace/Substitute differential expressions and functions with symbols.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21658](https://github.com/sympy/sympy/issues/21658) |
| **State** | open |
| **Labels** | `printing`, `printing.latex` |
| **Opened** | 2021-06-24 |
| **Updated** | 2021-06-25 |

## Body

Quick rundown:I need to "shorten" derivative expressions and functions because the total expressions are just too large and convoluted.
Like:
d f / dx - > f_x 
and
f(x,y,z) -> f 
These are just examples, the actual case scenario is a lot more complicated.

Like:

```python
t, x, y, z, c = sp.symbols("t x y z c")
u1 = sp.Function("u1")(t, x, y, z)
...
w2 = sp.Function("w2")(t, x, y, z)
φ = sp.Function("φ")(t, x, y, z, u1, u2, w1, w2)
```
As you can see, there are variables, functions and functions with other functions as arguments. 
I'm using Jupyter on VSCode which improves readability by giving the output in LaTeX format, but the terms are still huge with many differential operators.
Example:
![Git0](https://user-images.githubusercontent.com/80962489/123341753-ce492e80-d54e-11eb-8b72-ff86972e0645.png)

Desired results in the first cell, failed results in the second cell:

![Git1](https://user-images.githubusercontent.com/80962489/123341763-d30de280-d54e-11eb-8167-bde5ba34f32c.png)


My solution to the problem was this:

```python
lvar = sp.Matrix([t, x, y, z])
lwlf = sp.Matrix([u1, u2, w1, w2])
lfn1 = sp.Matrix([τ, ξ, γ, ζ])
lfn2 = sp.Matrix([φ, χ, ψ, ω])

def subs_it(func):
    #First we replace these functions u_a with symbols
    func = func.subs({
    u1:sp.symbols("u_1"),
    u2:sp.symbols("u_2"),
    w1:sp.symbols("w_1"),
    w2:sp.symbols("w_2")
    })
    #List of symbols 1
    lsb1 = [sp.symbols("u_1"),
            sp.symbols("w_1"),
            sp.symbols("u_2"),
            sp.symbols("w_2")
            ]
    
    for i in lsb1:
        for j in lvar:
            func = func.subs({
                sp.Derivative(i, j):sp.symbols(str(i) + str(j) )
            })
            
    #We want to perform the same thing now, for ξ^i and φ_a
    func = func.subs({
    τ:sp.symbols("τ"),
    ξ:sp.symbols("ξ"),
    γ:sp.symbols("γ"),
    ζ:sp.symbols("ζ"),
    φ:sp.symbols("φ"),
    χ:sp.symbols("χ"),
    ψ:sp.symbols("ψ"),
    ω:sp.symbols("ω")
    })
    #List of symbols 2
    lsb2 = [sp.symbols("τ"),
            sp.symbols("ξ"),
            sp.symbols("γ"),
            sp.symbols("ζ"),
            sp.symbols("φ"),
            sp.symbols("χ"),
            sp.symbols("ψ"),
            sp.symbols("ω")
            ]
    for i in lsb2:
        for j in lvar+lsb1:
            func = func.subs({
                sp.Derivative(i, j):sp.symbols(str(i) + "_" +str(j) )
            })
   
    return func
```
The 1st half of this helper function seemed to work. But the 2nd half seems to fail. I suspect it's because of the str() expressions but I don't know the right way.  Any ideas how? Is there a better way to handle this generally? 

Additionally: I'm aware there are faster ways to write the lists lsb1, lsb2 and the dictionaries for the substitution by iterating.
But I didn't know the proper syntax, so if anyone knows the "faster" way to do this, I'd appreciate showing, 

The subs function, is a brute force way which works. 
```python
def subs(func):
    func = func.subs({
    u1:sp.symbols("u_1"),
    u2:sp.symbols("u_2"),
    w1:sp.symbols("w_1"),
    w2:sp.symbols("w_2"),
    sp.Derivative(τ, t):sp.symbols("τ_t"),
    sp.Derivative(τ, x):sp.symbols("τ_x"),
    sp.Derivative(τ, y):sp.symbols("τ_y"),
    sp.Derivative(τ, z):sp.symbols("τ_z"),
    sp.Derivative(ξ, t):sp.symbols("ξ_t"),
    sp.Derivative(ξ, x):sp.symbols("ξ_x"),
   ...
   ...
   })
   return func
```

Finally, I believe there should be an integrated function in the SymPy package which "beautifies" large expressions like this. 

