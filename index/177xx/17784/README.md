# 17784: Expectation of a binomial random variable conditional on things it shouldn't need to be

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17784](https://github.com/sympy/sympy/issues/17784) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2019-10-23 |
| **Updated** | 2019-10-23 |

## Body

I think this is a situation that was encountered by @oscargus in https://github.com/sympy/sympy/issues/17165#issuecomment-514748083 - it's after cropping up for me trying to evaluate the expectation of a binomial random variable.
It should ideally be n*p regardless of if p/Abs(p-1) < 1 which implies p<1/2, (p in this context would be a probability 0<p<1) but the ratio given in the assumptions shouldn't matter - as can be seen in this example https://en.wikipedia.org/wiki/Binomial_distribution#Expectation .

Thanks for the good work, I'd love to help out with the project sometime but fixing this feels a bit over my head o_o .

```
# sympy.__version__
#
# '1.5.dev'
# taken from the master branch last thursday I think? 17th Oct) 

from sympy import *
from sympy.stats import *
p = Symbol(r"p",real = True,positive=True)
n= Symbol(r"n",integer=True,positive=True)
x= Symbol(r"x",integer=True,nonnegative=True)

binom = Binomial("Bin",n,p)
xpx = x*density(binom)(x)
Expect_binom = Sum(xpx,(x,0,n))

#so then i got myself on the sympy gitter and @asmeurer himself told me how to do it
#@Rizzey you can force the sum and the piecewise to reorder with piecewise_fold
#It looks like piecewise_fold(Expect_binom).doit() evaluates it
#if you call piecewise_fold(Expect_binom).doit().simplify() it gives npnp as the solution for the condition \frac{p}{|p-1|}\leq 1 
#I think there are still some simplification bugs here. You can open an issue...
evalled = piecewise_fold(Expect_binom).doit().simplify()
print(evalled)
#note: the condition is unnecessary - or at least it is when evaluated numerically
#p/Abs(1-p) = 9.0 which is not equal to or less than one!
numerical_evaluation = sum([xpx.subs({n:10,p:0.90}).subs({x:eks}) for eks in range(10+1)])
print(numerical_evaluation,"(should) = 9.0",numerical_evaluation==9.0)

```

EDIT:
output looks like this
```
Piecewise((Piecewise((n*p, p/Abs(p - 1) <= 1), ((1 - p)**n*Sum(p**x*x*(1 - p)**(-x)*binomial(n, x), (x, 0, n)), True)), n >= x), (0, True))
9.00000000000000 (should) = 9.0 True
```

