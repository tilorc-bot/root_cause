# 4435: Arbitrary constant type

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4435](https://github.com/sympy/sympy/issues/4435) |
| **State** | open |
| **Labels** | `simplify`, `solvers.dsolve`, `solvers.dsolve.constantsimp` |
| **Opened** | 2009-03-22 |
| **Updated** | 2026-10-22 |

## Body

Adding an arbitrary constant type would help with the simplification of the results of integration, specifically solutions to differential equations, but also just for indefinite integrals in general.  It would 
have most of the same properties as a regular constant, but, for example, `3*c1` would return c1 if it is 
called in a subroutine or c2 if it is called from the command prompt (there should probably be a simple 
key argument to make it return the same object that defaults to returning a different one).  The same for 
`c1+2`.  

The problem is that there is no way to tell that `2*x/(x**2 + c1), x/((x**2)/2+c1), and 2*x/(x**2+2*c1)` are 
all valid solutions to the differential equation `x*y'+x*y**2=y`.  The first is the cleanest of the three, the 
second is what sympy currently prints out, and the third is what it prints out after running simplify.

For example, the TI-89 has such a type.  Typing @k with k=0..255 represents an arbitrary constant, and 
results of the deSolve command use them.

p. Original issue for "#4435":https://github.com/sympy/sympy/issues/4435: "http://code.google.com/p/sympy/issues/detail?id=1336":http://code.google.com/p/sympy/issues/detail?id=1336

p. Original author: "https://code.google.com/u/asmeurer@gmail.com/":https://code.google.com/u/asmeurer@gmail.com/

p. Original owner: "https://code.google.com/u/asmeurer@gmail.com/":https://code.google.com/u/asmeurer@gmail.com/

