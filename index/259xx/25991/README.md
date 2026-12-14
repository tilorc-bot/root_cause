# 25991: Inconsistencies in as_leading_term, Series Expansion, and Limit Computations for Expressions Involving Square Roots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25991](https://github.com/sympy/sympy/issues/25991) |
| **State** | open |
| **Labels** | `limits`, `series` |
| **Opened** | 2023-12-16 |
| **Updated** | 2024-03-01 |

## Body

This issue is a follow up for the comments and reviews discussed as follows :
Currently Sympy has the following convention that is being followed in methods like _eval_as_leading_term method of classes like Pow where we have the following results:
```
>>> x=symbols('x',real=True)
>>> e=sqrt(x**2-x)
>>> e.as_leading_term(x,cdir=0)
sqrt(-x)
>>> e.as_leading_term(x,cdir=-1)
sqrt(-x)
>>> e.as_leading_term(x,cdir=+1)
sqrt(-x)
```
and what we may like to have as mentioned in thee following comment:https://github.com/sympy/sympy/issues/23625#issuecomment-1180115291
```
I*sqrt(x) if cdir=1 (or cdir > 0)
-I*sqrt(x) if cdir=-1 (or cdir < 0)
sqrt(-x) if cdir=0   
```
then we have the following anomaly when it comes to series expansion of such expressions like as follows 
```
>>> e.series(x, 0, 2,cdir=0)
I*sqrt(x) - I*x**(3/2)/2 + O(x**2)
>>> e.series(x, 0, 2,cdir=1)
I*sqrt(x) - I*x**(3/2)/2 + O(x**2)
>>> e.series(x, 0, 2,cdir=-1)
sqrt(-x) + (-x)**(3/2)/2 + O(x**2)
```
what we really want is that for atleast `cdir=0` we have the following result as also availbale in wolfram alpha
![Screenshot from 2023-12-16 12-35-53](https://github.com/sympy/sympy/assets/97181728/5048ba8f-289c-45ce-81d1-98a80494de34)
moreover we also have discrepancies in limit computation of such expression as follows :
```
>>> e=1/sqrt(-x)
>>> e.limit(x,0,dir='+')
-oo*I
>>> e.limit(x,0,dir='-')
oo
>>> e.limit(x,0)
-oo*I
```
which should have ideally returned nan(?) as a two sided limit does not exist
