# 4238: Description and Differentiation of vector, tensor, and multivector fields.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4238](https://github.com/sympy/sympy/issues/4238) |
| **State** | open |
| **Labels** | `Enhancement`, `functions`, `imported`, `tensor`, `vector` |
| **Opened** | 2008-10-07 |
| **Updated** | 2021-11-19 |

## Body

bc.. As an example consider a vector field (A1,A2,A3) where each of the A's is a
function of (x1,x2,x3).  First you would like to declare the A's as
functions of (x1,x2,x3) in the following way.  Let x = [x1,x2,x3], a list
of variables and declare the function via A1 = Function('A1',x).  The
reason for this is to allow one to automate the declaring of functions so
that if there are many function to declare as functions of the same
variable set [x1,x2,x3] it could be done with a simple loop.  For example
in the space time geometric algebra the independent variables are
[x0,x1,x2,x3] and the number of scalar functions needed to describe a
general multivector field are 16.  Also one should also be able to suppress
the independent variables when printing the function so that there should
be switch so that print A1 only prints A1 and not A1(x1,x2,x3).  Likewise
for example when differentiating A1 with respect to x1, print diff(A1,x1)
should output either d(A1)/dx1 or d(A1(x1,x2,x3))/dx1 depending on how your
output switch is set.  Note that this request only applies to the scalar
function coefficients of the field.  The use should determine all of the
remaining field chacteristics.

p. Original issue for "#4238":https://github.com/sympy/sympy/issues/4238: "http://code.google.com/p/sympy/issues/detail?id=1139":http://code.google.com/p/sympy/issues/detail?id=1139

p. Original author: "https://code.google.com/u/100789173971217230647/":https://code.google.com/u/100789173971217230647/

p. Original owner: "https://code.google.com/u/100789173971217230647/":https://code.google.com/u/100789173971217230647/

