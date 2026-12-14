# 17592: dsolve should recognise the ODE for the hypergeometric or Meijer-G functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17592](https://github.com/sympy/sympy/issues/17592) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-09-08 |
| **Updated** | 2020-03-06 |

## Body

Wide classes of functions can be represented as either generalised hypergeometric functions or Meijer-G functions:
https://en.wikipedia.org/wiki/Generalized_hypergeometric_function#Differentiation
https://en.wikipedia.org/wiki/Meijer_G-function#Differential_equation
Each class can satisfy a number of linear ODEs of any given order.

This suggests a possible strategy for dsolve:

1. Check the order of an ODE
2. Enumerate the possible hypergeometric or Meijer-G ODEs of that order
3. Find a matching ODE and give the solution as the corresponding function
4. Simplify or rewrite the solution if possible using e.g. hyperexpand

I think either of these would significantly increase dsolve's capability with linear ODEs.

I don't have much experience of these functions so I'm not sure which is a better target. Definite integration in SymPy makes use of the Meijer-G function so maybe that is what dsolve should use as well.

Perhaps someone with more experience of these functions can advise on a good approach here...
