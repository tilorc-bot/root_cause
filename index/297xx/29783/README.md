# 29783: Experiencing "NameError: name 'DiracDelta' is not defined" when getting samples

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29783](https://github.com/sympy/sympy/issues/29783) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-05-20 |
| **Updated** | 2026-05-21 |

## Body

predecessor report: [https://github.com/sympy/sympy/issues/23882](https://github.com/sympy/sympy/issues/23882)

After creating a continuous random variable using:
```python
ContinuousRV(x, DiracDelta(x - c) )
```
and successfully getting its mean, variance, skew, and kurtosis, 
the program experiences a NameError when getting samples.

The similar process for the exponential distribution is successful.

code:
```python
#!/bin/python3
""" Degenerate.py Test creation of a constant value degenerate sympy probability distribution
"""
"""
from scipy.stats import skew, kurtosis # https://www.kaggle.com/code/sandhyakrishnan02/normal-distribution-skewness-and-kurtosis
moment3=skew  # returns the (actual moment - 3) # Fisher-Pearson  https://en.wikipedia.org/wiki/Skewness
moment4=kurtosis
"""
from sympy import Symbol, symbols, Interval, Lambda, S, DiracDelta, evalf 
from sympy.stats import skewness, kurtosis, Normal, Exponential, Weibull, ContinuousRV, density, ContinuousDistributionHandmade, E, variance, DiscreteUniform, density, sample

Mean=E
Variance=variance
Skew=skewness
Kurtosis=kurtosis

x, c = symbols('x c', real=True)

#Exponential 

lam = symbols("lam", positive=True)
Ex = Exponential("Ex", lam)
#print(f'{E=} {Mean(E)=}\t {Variance(E)=}\t {Skew(E)=}\t {Kurtosis(E)=} ')
print(f'\n{(Z:=Ex)=}\t\t {Mean(Z)=}\t\t {Variance(Z)=}\t\t {Skew(Z)=}\t\t {Kurtosis(Z)=}\n ')
several=sample(Ex.subs(lam,0.005),size=10)
print(several,"\n")

#Degenerate Constant

mrpt=0.0005

print(f'{DiracDelta=} {type(DiracDelta)=}')
DDCRV = ContinuousRV(x, DiracDelta(x - c) )
print(f'{(Z:=DDCRV)=}\t\t {Mean(Z)=}\t\t {Variance(Z)=}\t\t {Skew(Z)=}\t\t {Kurtosis(Z)=}\n ')
several=sample(DDCRV.subs(c,mrpt),size=10)
print(several)

quit()

```

output:
```
Z:=Ex)=Ex               Mean(Z)=1/lam           Variance(Z)=lam**(-2)           Skew(Z)=2               Kurtosis(Z)=9
 
[270.60825842 360.8866985   99.35764269 355.79968261  13.04386639
  79.65299493  72.32662107  51.63504476   5.51574549 439.68627145] 

DiracDelta=DiracDelta type(DiracDelta)=<class 'sympy.core.function.FunctionClass'>
(Z:=DDCRV)=x             Mean(Z)=c               Variance(Z)=0           Skew(Z)=nan             Kurtosis(Z)=nan
 
Traceback (most recent call last):
  File "/home/dakra/degenerate.py", line 35, in <module>
    several=sample(DDCRV.subs(c,mrpt),size=10)
  File "/home/dakra/.local/lib/python3.13/site-packages/sympy/stats/rv.py", line 1188, in sample
    return next(iterator)
  File "/home/dakra/.local/lib/python3.13/site-packages/sympy/stats/rv.py", line 1358, in return_generator_finite
    d = ps.sample(size=(numsamples,) + ((size,) if isinstance(size, int) else size),
                  library=library, seed=seed) # a dictionary that maps RVs to values
  File "/home/dakra/.local/lib/python3.13/site-packages/sympy/stats/crv.py", line 489, in sample
    return {self.value: self.distribution.sample(size, library=library, seed=seed)}
                        ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/dakra/.local/lib/python3.13/site-packages/sympy/stats/rv.py", line 1621, in sample
    samps = do_sample_scipy(self, size, rand_state)
  File "/usr/lib/python3.13/functools.py", line 934, in wrapper
    return dispatch(args[0].__class__)(*args, **kw)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/home/dakra/.local/lib/python3.13/site-packages/sympy/stats/sampling/sample_scipy.py", line 41, in _
    return scipy_rv.rvs(size=size, random_state=seed)
           ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/dist-packages/scipy/stats/_distn_infrastructure.py", line 1120, in rvs
    vals = self._rvs(*args, size=size, random_state=random_state)
  File "/usr/local/lib/python3.13/dist-packages/scipy/stats/_distn_infrastructure.py", line 1046, in _rvs
    Y = self._ppf(U, *args)
  File "/usr/local/lib/python3.13/dist-packages/scipy/stats/_distn_infrastructure.py", line 1061, in _ppf
    return self._ppfvec(q, *args)
           ~~~~~~~~~~~~^^^^^^^^^^
  File "/usr/lib/python3/dist-packages/numpy/lib/_function_base_impl.py", line 2522, in __call__
    return self._call_as_normal(*args, **kwargs)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3/dist-packages/numpy/lib/_function_base_impl.py", line 2515, in _call_as_normal
    return self._vectorize_call(func=func, args=vargs)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3/dist-packages/numpy/lib/_function_base_impl.py", line 2605, in _vectorize_call
    outputs = ufunc(*inputs)
  File "/usr/local/lib/python3.13/dist-packages/scipy/stats/_distn_infrastructure.py", line 1969, in _ppf_single
    while self._ppf_to_solve(left, q, *args) > 0.:
          ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/dist-packages/scipy/stats/_distn_infrastructure.py", line 1961, in _ppf_to_solve
    return self.cdf(*(x, )+args)-q
           ~~~~~~~~^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/dist-packages/scipy/stats/_distn_infrastructure.py", line 2158, in cdf
    place(output, cond, self._cdf(*goodargs))
                        ~~~~~~~~~^^^^^^^^^^^
  File "/usr/local/lib/python3.13/dist-packages/scipy/stats/_distn_infrastructure.py", line 2019, in _cdf
    return self._cdfvec(x, *args)
           ~~~~~~~~~~~~^^^^^^^^^^
  File "/usr/lib/python3/dist-packages/numpy/lib/_function_base_impl.py", line 2522, in __call__
    return self._call_as_normal(*args, **kwargs)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3/dist-packages/numpy/lib/_function_base_impl.py", line 2515, in _call_as_normal
    return self._vectorize_call(func=func, args=vargs)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3/dist-packages/numpy/lib/_function_base_impl.py", line 2605, in _vectorize_call
    outputs = ufunc(*inputs)
  File "/usr/local/lib/python3.13/dist-packages/scipy/stats/_distn_infrastructure.py", line 2016, in _cdf_single
    return integrate.quad(self._pdf, _a, x, args=args)[0]
           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/dist-packages/scipy/integrate/_quadpack_py.py", line 460, in quad
    retval = _quad(func, a, b, args, full_output, epsabs, epsrel, limit,
                   points)
  File "/usr/local/lib/python3.13/dist-packages/scipy/integrate/_quadpack_py.py", line 609, in _quad
    return _quadpack._qagie(func, bound, infbounds, args, full_output,
           ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                            epsabs, epsrel, limit)
                            ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/dakra/.local/lib/python3.13/site-packages/sympy/stats/sampling/sample_scipy.py", line 37, in _pdf
    return handmade_pdf(x)
  File "<lambdifygenerated-3>", line 2, in _lambdifygenerated
    return DiracDelta(Dummy_268 - 0.0005)
           ^^^^^^^^^^
NameError: name 'DiracDelta' is not defined


------------------
(program exited with code: 1)
Press return to continue
```

