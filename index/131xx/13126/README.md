# 13126: resultant is extremely slow with polynomials that have many symbolic denominators because it first tries to cancel all of them

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13126](https://github.com/sympy/sympy/issues/13126) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2017-08-14 |
| **Updated** | 2019-03-01 |

## Body

This example is a smaller polynomial since this method would never actually finish with the ones I was using:
```
>>> timeit.timeit("resultant(x + c5 , -root + x*(-2*c5*c7 - 6*c5*c8 - 12*c5*c9 + 2*c6**2 + 6*c6*c7 + 6*c6*c8 + 4*c6*c9 + 6*c7**2 + 16*c7*c8 + 18*c7*c9 + 12*c8**2 + 30*c8*c9 + 20*c9**2) + (-2*c1*c5*c6*e - 2*c1*c5*c6 - 6*c1*c5*c7*e - 6*c1*c5*c7 - 12*c1*c5*c8*e - 12*c1*c5*c8 - 20*c1*c5*c9*e - 20*c1*c5*c9 - 2*c1*c6*c8*e - 2*c1*c6*c8 - 6*c1*c6*c9*e - 6*c1*c6*c9 + 2*c1*c7**2*e - 12*c6*c8**2 + 72*c6*c8*c9*e - 24*c6*c8*c9 + 36*c6*c9**2*e - 12*c6*c9**2 + 12*c7**3*e - 4*c7**3 + 36*c7**2*c8*e - 12*c7**2*c8 + 36*c7**2*c9*e - 12*c7**2*c9 + 36*c7*c8**2*e - 12*c7*c8**2 + 72*c7*c8*c9*e - 24*c7*c8*c9 + 36*c7*c9**2*e - 12*c7*c9**2 + 12*c8**3*e - 4*c8**3 + 36*c8**2*c9*e - 12*c8**2*c9 + 36*c8*c9**2*e - 12*c8*c9**2 + 12*c9**3*e - 4*c9**3)/(e + 1) , x)", globals=globals(), number=1)
8.339502989016815
```
Notice the /(e+1) at the end. This one has it removed:
```
>>> timeit.timeit("resultant(x + c5 , -root + x*(-2*c5*c7 - 6*c5*c8 - 12*c5*c9 + 2*c6**2 + 6*c6*c7 + 6*c6*c8 + 4*c6*c9 + 6*c7**2 + 16*c7*c8 + 18*c7*c9 + 12*c8**2 + 30*c8*c9 + 20*c9**2) + (-2*c1*c5*c6*e - 2*c1*c5*c6 - 6*c1*c5*c7*e - 6*c1*c5*c7 - 12*c1*c5*c8*e - 12*c1*c5*c8 - 20*c1*c5*c9*e - 20*c1*c5*c9 - 2*c1*c6*c8*e - 2*c1*c6*c8 - 6*c1*c6*c9*e - 6*c1*c6*c9 + 2*c1*c7**2*e - 12*c6*c8**2 + 72*c6*c8*c9*e - 24*c6*c8*c9 + 36*c6*c9**2*e - 12*c6*c9**2 + 12*c7**3*e - 4*c7**3 + 36*c7**2*c8*e - 12*c7**2*c8 + 36*c7**2*c9*e - 12*c7**2*c9 + 36*c7*c8**2*e - 12*c7*c8**2 + 72*c7*c8*c9*e - 24*c7*c8*c9 + 36*c7*c9**2*e - 12*c7*c9**2 + 12*c8**3*e - 4*c8**3 + 36*c8**2*c9*e - 12*c8**2*c9 + 36*c8*c9**2*e - 12*c8*c9**2 + 12*c9**3*e - 4*c9**3) , x)", globals=globals(), number=1)
0.3477271449668026
```
This was making my routine unacceptably slow, so I went looking for the bottleneck and I found it here:
```python
class FracElement(DomainElement, DefaultPrinting, CantSympify):
    def new(f, numer, denom):
        return f.raw_new(*numer.cancel(denom))
```
To represent each term, it first creates a `FracElement` which first tries to use `cofactors` to cancel the fractions. With big polynomials that have a lot of these, this can take a long time.

I changed it so it does not try to cancel:
```python
def new(f, numer, denom):
    return f.raw_new(numer, denom)
```
And these were the times:
```
>>> timeit.timeit("resultant(x + c5 , -root + x*(-2*c5*c7 - 6*c5*c8 - 12*c5*c9 + 2*c6**2 + 6*c6*c7 + 6*c6*c8 + 4*c6*c9 + 6*c7**2 + 16*c7*c8 + 18*c7*c9 + 12*c8**2 + 30*c8*c9 + 20*c9**2) + (-2*c1*c5*c6*e - 2*c1*c5*c6 - 6*c1*c5*c7*e - 6*c1*c5*c7 - 12*c1*c5*c8*e - 12*c1*c5*c8 - 20*c1*c5*c9*e - 20*c1*c5*c9 - 2*c1*c6*c8*e - 2*c1*c6*c8 - 6*c1*c6*c9*e - 6*c1*c6*c9 + 2*c1*c7**2*e - 12*c6*c8**2 + 72*c6*c8*c9*e - 24*c6*c8*c9 + 36*c6*c9**2*e - 12*c6*c9**2 + 12*c7**3*e - 4*c7**3 + 36*c7**2*c8*e - 12*c7**2*c8 + 36*c7**2*c9*e - 12*c7**2*c9 + 36*c7*c8**2*e - 12*c7*c8**2 + 72*c7*c8*c9*e - 24*c7*c8*c9 + 36*c7*c9**2*e - 12*c7*c9**2 + 12*c8**3*e - 4*c8**3 + 36*c8**2*c9*e - 12*c8**2*c9 + 36*c8*c9**2*e - 12*c8*c9**2 + 12*c9**3*e - 4*c9**3)/(e + 1) , x)", globals=globals(), number=1)
0.5067188764956881

>>> timeit.timeit("resultant(x + c5 , -root + x*(-2*c5*c7 - 6*c5*c8 - 12*c5*c9 + 2*c6**2 + 6*c6*c7 + 6*c6*c8 + 4*c6*c9 + 6*c7**2 + 16*c7*c8 + 18*c7*c9 + 12*c8**2 + 30*c8*c9 + 20*c9**2) + (-2*c1*c5*c6*e - 2*c1*c5*c6 - 6*c1*c5*c7*e - 6*c1*c5*c7 - 12*c1*c5*c8*e - 12*c1*c5*c8 - 20*c1*c5*c9*e - 20*c1*c5*c9 - 2*c1*c6*c8*e - 2*c1*c6*c8 - 6*c1*c6*c9*e - 6*c1*c6*c9 + 2*c1*c7**2*e - 12*c6*c8**2 + 72*c6*c8*c9*e - 24*c6*c8*c9 + 36*c6*c9**2*e - 12*c6*c9**2 + 12*c7**3*e - 4*c7**3 + 36*c7**2*c8*e - 12*c7**2*c8 + 36*c7**2*c9*e - 12*c7**2*c9 + 36*c7*c8**2*e - 12*c7*c8**2 + 72*c7*c8*c9*e - 24*c7*c8*c9 + 36*c7*c9**2*e - 12*c7*c9**2 + 12*c8**3*e - 4*c8**3 + 36*c8**2*c9*e - 12*c8**2*c9 + 36*c8*c9**2*e - 12*c8*c9**2 + 12*c9**3*e - 4*c9**3) , x)", globals=globals(), number=1)
0.3413629949501229
```

I'm not sure if this canceling is critical for calculating the resultant correctly. I'm guessing it's not, so perhaps by default the `new` method shouldn't cancel; If canceling is desired, it could be explicitly called when necessary. Should I make a pull request for that?
