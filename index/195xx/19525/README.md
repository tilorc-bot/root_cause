# 19525: Idea for improving speed of `simplify()` with proof of principle code

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19525](https://github.com/sympy/sympy/issues/19525) |
| **State** | open |
| **Labels** | `Performance`, `simplify` |
| **Opened** | 2020-06-10 |
| **Updated** | 2020-06-11 |

## Body

I have not got time to work on this now. Maybe somebody else has time and is interested...

Below  is a proof of principle for using hashes to speed up simplification by substituting symbols for equivalent expressions.  In many examples I have tried this has improved the speed by more than a factor of 50. This will not always improve the speed of `simplify()`, but adds minimal extra time to the process. The basic idea is the same as used by someone doing algebra by hand, where complex expressions may be represented as a single symbol to facilitate simplification and cancellation. The speedup is significant when there is significant cancellation.

* __Example 1__ (not in python, but algebra, not example likely to show much speed up because of simplicity)
```
A = a*x^2 + b*x +c
C = x^2 + d*x
D = (A + C)^2 - C^2
```
By hand you would probably simplify by expanding the expression using the capital letters and then substitute in the polynomials.

Sympy substitutes in the polynomials before any simplification is carried out. The "proof of principle" code uses the hashes of expression to do things in the first "by hand" order.

* __Example 2__ (in python, definitely shows speed up)
presimpstst() is the function call that rewrites the expression with a single symbol for all equivalent sub-expressions. Notice how much slower the process is without the substitution before simplification [7] versus with substitution before simplification [6]. The speed up is about a factor of 50.
```
In [5]: r1=poly(x**6+3*x+7).root(1)                                             

In [6]: %time simplify(presimpstst(cos(r1)+I*sin(r1)-exp(I*r1))[0])             
CPU times: user 596 ms, sys: 8.09 ms, total: 604 ms
Wall time: 603 ms
Out[6]: 0

In [7]: %time simplify(cos(r1)+I*sin(r1)-exp(I*r1))                             
CPU times: user 33.4 s, sys: 8.75 ms, total: 33.4 s
Wall time: 33.4 s
Out[7]: 0
```
# Proof of Principle Code

Note: this code needs work. Known issues/concerns:

1. The assumption is made that `hash(a)==hash(b) -> a==b`. This is not guaranteed in SymPy. Thus if two expressions have the same hash their subexpressions will need to be checked to verify equivalence.
1. Some entities (e.g. numerical values like` pi` or `I`) which should not be substituted for are not being checked.
1. If incorporated into `simplify`, the substitutions would have to be undone after simplifying and then `simplify` would need to be called again on the back substituted result.
1. There are probably more...
```
"""
Proof of principle using hashes to speed up simplification by substituting
symbols for equivalent expressions.
"""
from sympy.core.expr import Expr
from sympy.core.symbol import Symbol
from sympy.core.numbers import *

def presimpstst(expr):
    def makehashtable(expr, hashtable=[]):
        for obj in expr.args:
            if len(hashtable) == 0:
                hashtable.append([obj.__hash__(), obj])
            else:
                found = False
                for k in range(len(hashtable)):
                    if hashtable[k][0] == obj.__hash__():
                        (hashtable[k]).app`end(obj)
                        found = True
                if not (found):
                    hashtable.append([obj.__hash__(), obj])
            if isinstance(obj, Expr):
                makehashtable(obj, hashtable)
        pass

    def makesublst(expr):
        lst = []
        fnllst = []
        makehashtable(expr, lst)
        for i in range(len(lst)):
            if len(lst[i]) > 2 and not (isinstance(lst[i][1], Integer)
                                        or isinstance(lst[i][1], float)
                                        or isinstance(lst[i][1], Symbol)):
                if lst[i][1] != I:
                    fnllst.append(lst[i])
        return fnllst

    def crawlexprtree(expr, subhash, hashidx, didsubs=False):
        exprtype=type(expr)
        tempargs = list(expr.args)
        for k in range(len(tempargs)):
            if tempargs[k].__hash__() == subhash:
                tempsym = Symbol('sub_'+str(hashidx))
                tempargs[k] = tempsym
                didsubs = True
            if isinstance(tempargs[k],Expr):
                if tempargs[k] != I:
                    if not(isinstance(tempargs[k],Symbol)
                           or isinstance(tempargs[k],float)
                           or isinstance(tempargs[k],Integer)
                           or isinstance(tempargs[k],Number)):
                        tempargs[k], didsubs = crawlexprtree(tempargs[k],
                                                             subhash, hashidx,
                                                             didsubs)
        tempargs = tuple(tempargs)
        newexpr = exprtype(*tempargs)
        return newexpr, didsubs
    sublst = makesublst(expr)
    didsublst = [False]*len(sublst)
    exprtype=type(expr)
    temp = expr
    for k in range(len(sublst)):
        temp,didsublst[k] = crawlexprtree(temp, sublst[k][0], k)
    return temp,didsublst
```
