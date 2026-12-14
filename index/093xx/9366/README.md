# 9366: rootof: Constructing RootOfs with polys containing RootOf coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9366](https://github.com/sympy/sympy/issues/9366) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2015-05-02 |
| **Updated** | 2019-03-22 |

## Body

This is a feature request to make it possible to construct `RootOf`s containing `RootOf`s like so:

``` python
from sympy import Poly, RootOf
from sympy.abc import x,y

aroot = RootOf(x**7 + x + 1, 0, radicals=False)
p = RootOf(y**2 - aroot, 0, radicals=False)
```

I did a little investigating of my own to see what is preventing the current implementation from supporting this. Here's what I've done so far. It's incredible naive but since I'm unfamiliar with the internals of Sympy domains it's the best I can do at the moment. I would be happy to do what I can to make this work. It would be a humungous benefit to my own project!
1. When running the code above we get a `NotImplementedError` during construction of the `RootOf` object. I didn't see where in [`RootOf.__new__`](https://github.com/sympy/sympy/blob/master/sympy/polys/rootoftools.py#L54) why this is an issue so I started by commenting out [Lines 97-98](https://github.com/sympy/sympy/blob/master/sympy/polys/rootoftools.py#L97) from `rootoftools.py` just to see what would happen.
   
   ```
   if not dom.is_ZZ:                                                                                                                                              
       raise NotImplementedError("RootOf is not supported over %s" % dom)                                                                                         
   ```
2. Executing the example again brought us to a `DomainError` while trying to compute the isolating intervals of the root. In particular, [`RootOf._get_reals_sqf`](https://github.com/sympy/sympy/blob/master/sympy/polys/rootoftools.py#L152) makes a call to [`rootofisolation.dup_isolate_real_roots_sqf`](https://github.com/sympy/sympy/blob/master/sympy/polys/rootisolation.py#L490) with the following arguments:
   - `f = [EX(1), EX(0), EX(-RootOf(x**7 + x + 1, 0))]`
   - `K = EX`
   - `eps, inf, sup = None`,
   - `basis = False`
   - `fast = True`
   
   The error is raised on [Lines 503-504](https://github.com/sympy/sympy/blob/master/sympy/polys/rootisolation.py#L503) because `EX` is not `ZZ`. See [Trace 1] below for the stack trace. So, continuing this line of inquiry I commented out those lines.
3. What follows next is beyond my immediate understanding. I suggest taking at look at [Trace 2] below but from what little I understand it looks like an error occurs in trying to coerce some input values to [`_mobius_to_interval`](https://github.com/sympy/sympy/blob/master/sympy/polys/rootisolation.py#L144) to the field `EX`. In this case, the inputs to this function are
   - `M = (EX(0), EX(1), EX(1), EX(1))`
   - `field = EX`
   
   The error occurs when trying to execute `EX(M[0],M[2])`. A full trace is below at [Trace 2].

At this point I stopped because I don't know enough about the inner workings of domains to make any decent judgements. If anyone would like to play around I [created a branch](https://github.com/cswiercz/sympy/tree/rootofrootof) with the above two sections commented out. Again, I would be happy to work with someone more qualified to get this working!
## [Trace 1] After First Commenting

```
---------------------------------------------------------------------------
DomainError                               Traceback (most recent call last)
<ipython-input-4-cc81d1e3e947> in <module>()
      1 get_ipython().magic(u'pdb 0')
      2 
----> 3 p = RootOf(y**2 - r, 0, radicals=False)
      4 print p

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootoftools.pyc in __new__(cls, f, x, index, radicals, expand)
     98         #     raise NotImplementedError("RootOf is not supported over %s" % dom)
     99 
--> 100         root = cls._indexed_root(poly, index)
    101         return coeff*cls._postprocess_root(root, radicals)
    102 

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootoftools.pyc in _indexed_root(cls, poly, index)
    406         (_, factors) = poly.factor_list()
    407 
--> 408         reals = cls._get_reals(factors)
    409         reals_count = cls._count_roots(reals)
    410 

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootoftools.pyc in _get_reals(cls, factors)
    178 
    179         for factor, k in factors:
--> 180             real_part = cls._get_reals_sqf(factor)
    181             reals.extend([ (root, factor, k) for root in real_part ])
    182 

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootoftools.pyc in _get_reals_sqf(cls, factor)
    157             _reals_cache[factor] = real_part = \
    158                 dup_isolate_real_roots_sqf(
--> 159                     factor.rep.rep, factor.rep.dom, blackbox=True)
    160 
    161         return real_part

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootisolation.pyc in dup_isolate_real_roots_sqf(f, K, eps, inf, sup, fast, blackbox)
    502         (_, f), K = dup_clear_denoms(f, K, convert=True), K.get_ring()
    503     elif not K.is_ZZ:
--> 504         raise DomainError("isolation of real roots not supported over %s" % K)
    505 
    506     if dup_degree(f) <= 0:

DomainError: isolation of real roots not supported over EX
```
## [Trace 2] After Second Commenting

```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-4-f3b6aafd55bc> in <module>()
      1 get_ipython().magic(u'pdb 1')
      2 
----> 3 p = RootOf(y**2 - r, 0, radicals=False)
      4 print p

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootoftools.pyc in __new__(cls, f, x, index, radicals, expand)
     98         #     raise NotImplementedError("RootOf is not supported over %s" % dom)
     99 
--> 100         root = cls._indexed_root(poly, index)
    101         return coeff*cls._postprocess_root(root, radicals)
    102 

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootoftools.pyc in _indexed_root(cls, poly, index)
    406         (_, factors) = poly.factor_list()
    407 
--> 408         reals = cls._get_reals(factors)
    409         reals_count = cls._count_roots(reals)
    410 

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootoftools.pyc in _get_reals(cls, factors)
    178 
    179         for factor, k in factors:
--> 180             real_part = cls._get_reals_sqf(factor)
    181             reals.extend([ (root, factor, k) for root in real_part ])
    182 

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootoftools.pyc in _get_reals_sqf(cls, factor)
    157             _reals_cache[factor] = real_part = \
    158                 dup_isolate_real_roots_sqf(
--> 159                     factor.rep.rep, factor.rep.dom, blackbox=True)
    160 
    161         return real_part

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootisolation.pyc in dup_isolate_real_roots_sqf(f, K, eps, inf, sup, fast, blackbox)
    509     I_zero, f = _isolate_zero(f, K, inf, sup, basis=False, sqf=True)
    510 
--> 511     I_neg = dup_inner_isolate_negative_roots(f, K, eps=eps, inf=inf, sup=sup, fast=fast)
    512     I_pos = dup_inner_isolate_positive_roots(f, K, eps=eps, inf=inf, sup=sup, fast=fast)
    513 

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootisolation.pyc in dup_inner_isolate_negative_roots(f, K, inf, sup, eps, fast, mobius)
    463     elif not mobius:
    464         for f, M in roots:
--> 465             u, v = _mobius_to_interval(M, F)
    466             results.append((-v, -u))
    467     else:

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/rootisolation.pyc in _mobius_to_interval(M, field)
    146     a, b, c, d = M
    147 
--> 148     s, t = field(a, c), field(b, d)
    149 
    150     if s <= t:

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/domains/domain.pyc in __call__(self, *args)
     70     def __call__(self, *args):
     71         """Construct an element of ``self`` domain from ``args``. """
---> 72         return self.new(*args)
     73 
     74     def normal(self, *args):

/Users/cswiercz/.local/lib/python2.7/site-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/polys/domains/domain.pyc in new(self, *args)
     62 
     63     def new(self, *args):
---> 64         return self.dtype(*args)
     65 
     66     @property

TypeError: __init__() takes exactly 2 arguments (3 given)
```

