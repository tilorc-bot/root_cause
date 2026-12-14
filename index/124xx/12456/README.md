# 12456: integrate() chokes even though expected result is easily expressible

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12456](https://github.com/sympy/sympy/issues/12456) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2017-03-29 |
| **Updated** | 2019-08-13 |

## Body

I tired using sympy to derive the Kullback-Leibler divergence between two (arbitrary) Beta distributions, but I get stuck in integrate():
```
import sympy as sp
import sympy.stats as sps

a1 = sp.Symbol('a1', positive=True)
b1 = sp.Symbol('b1', positive=True)

beta1 = sps.Beta('beta1', a1, b1)

a2 = sp.Symbol('a2', positive=True)
b2 = sp.Symbol('b2', positive=True)

beta2 = sps.Beta('beta2', a2, b2)

p = sp.Symbol('p')

pdf1 = sps.density(beta1)
pdf2 = sps.density(beta2)

# Doesn't finish in 24 hours:
kld = sp.integrate(pdf2(p) * sp.log(pdf2(p)/pdf1(p)), (p, 0, 1))
```
Now I wasn't very surprised by this, until I found [an expression for the integral in terms of beta and digamma functions on Wikipedia](https://en.wikipedia.org/wiki/Beta_distribution#Quantities_of_information_.28entropy.29). This expression can easily be entered into sympy, which makes me a bit surprised that integrate() couldn't find it by itself:
```
kld = sp.log(sp.beta(a1, b1) / sp.beta(a2, b2)) + (a2 - a1) * sp.digamma(a2) + (b2 - b1) * sp.digamma(b2) + \
      (a1 - a2 + b1 - b2) * sp.digamma(a2 + b2)

print "KL(Beta[3, 3] || Beta[1, 1]) = ", kld.subs(a2, 3).subs(b2, 3).subs(a1, 1).subs(b1, 1).evalf()
print "KL(Beta[1, 1] || Beta[3, 3]) = ", kld.subs(a2, 1).subs(b2, 1).subs(a1, 3).subs(b1, 3).evalf()
print "KL(Beta[3,.5] || Beta[.5,3]) = ", kld.subs(a2, 3).subs(b2, 0.5).subs(a1, 0.5).subs(b1, 3).evalf()
print "KL(Beta[.5,3] || Beta[3,.5]) = ", kld.subs(a2, 0.5).subs(b2, 3).subs(a1, 3).subs(b1, 0.5).evalf()
```
The output seems in line with the examples listed on Wikipedia:
```
KL(Beta[3, 3] || Beta[1, 1]) =  0.267864048328822
KL(Beta[1, 1] || Beta[3, 3]) =  0.598802618337845
KL(Beta[3,.5] || Beta[.5,3]) =  7.21573590279973
KL(Beta[.5,3] || Beta[3,.5]) =  7.21573590279973
```
So shouldn't integrate() have been able to find that expression for `kld` by itself?
