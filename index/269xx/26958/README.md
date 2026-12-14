# 26958: lambdify maps spherical Bessel functions in the wrong way

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26958](https://github.com/sympy/sympy/issues/26958) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2024-08-13 |
| **Updated** | 2024-08-15 |

## Body

Lambdify fails to correctly map the specific partial derivative

$\frac{\partial^2 R(n,k,r,r_p)}{\partial r \partial r_p},$  
$R(n,k,r,r_p) = j_n(k r_p) (j_n(k r)+j y_n(k r)).$

Here, $j_n$ and $y_n$ are the **spherical** Bessel functions `sympy.functions.special.bessel.jn`, `sympy.functions.special.bessel.yn`. The corresponding numerical routines in scipy are `scipy.special.spherical_jn`, `scipy.special.spherical_yn`, not to be confused with the conventional (cylindrical) Bessel functions `scipy.special.jv`, `scipy.special.yv`. 

Now, sympy symbolically does resolve the partial derivate in the right way:
```python
import sympy as sy
n, k, rr, rr_p = sy.symbols("n k r rp")
R = sy.functions.special.bessel.jn(n,k*rr_p)*(sy.functions.special.bessel.jn(n,k*rr)+sy.I*sy.functions.special.bessel.yn(n,k*rr))

display(sy.diff(R,rr,rr_p))
```
$k^{2} \left(j_{n - 1}\left(k rp\right) - \frac{\left(n + 1\right) j_{n}\left(k rp\right)}{k rp}\right) \left(i \left(y_{n - 1}\left(k r\right) - \frac{\left(n + 1\right) y_{n}\left(k r\right)}{k r}\right) + j_{n - 1}\left(k r\right) - \frac{\left(n + 1\right) j_{n}\left(k r\right)}{k r}\right),$ 

However, if I use lambdify, the wrong result is returned. This can be seen by comparison with the explicit solution manually mapped to scipy:

```python
import numpy as np
import scipy.special as sp
import matplotlib.pyplot as plt


# use of sympy's lambdify
r_fun_sy = sy.lambdify([n,k,rr,rr_p], sy.diff(R,rr,rr_p), modules=["scipy"], cse=False, docstring_limit=None)

# explicit solution via scipy.special.jn, scipy.special.yn
def r_fun_sp_a(n,k,rr,rr_p):
    return k**2*(sp.spherical_jn(n-1,k*rr_p)-(n+1)/k/rr_p*sp.spherical_jn(n,k*rr_p))*\
    (1j*(sp.spherical_yn(n-1,k*rr)-(n+1)/k/rr*sp.spherical_yn(n,k*rr)) \
    +sp.spherical_jn(n-1,k*rr)-(n+1)/k/rr*sp.spherical_jn(n,k*rr))

# explicit solution via scipy.special.jv, scipy.special.yv
def r_fun_sp_b(n,k,rr,rr_p):
    return k**2*(sp.jv(n-1,k*rr_p)-(n+1)/k/rr_p*sp.jv(n,k*rr_p))*\
    (1j*(sp.yv(n-1,k*rr)-(n+1)/k/rr*sp.yv(n,k*rr)) \
    +sp.jv(n-1,k*rr)-(n+1)/k/rr*sp.jv(n,k*rr))
    
# e.g.
kk = 1
nn = 1
x_0 = 1
r_v = np.linspace(1,20,50)

R_t1 = [r_fun_sy(nn,kk,_,x_0) for _ in r_v]
R_t2_a = [r_fun_sp_a(nn,kk,_,x_0) for _ in r_v]
R_t2_b = [r_fun_sp_b(nn,kk,_,x_0) for _ in r_v]

fig = plt.figure()
ax = fig.add_subplot(1,1,1)
ax.plot(r_v, np.real(R_t1), label="sympy", color='tab:red')
ax.plot(r_v, np.real(R_t2_a), label="scipy, jn, yn", color='tab:blue')
ax.plot(r_v, np.real(R_t2_b), label="scipy, jv, yv", color='tab:green', linestyle='dashed')
ax.grid()
ax.legend()
```
<img src="https://github.com/user-attachments/assets/64f9a362-db90-4955-8c7e-215c336743fa" width="400">

The plot shows that the solution via lambdify does not agree with the result obtained by use of scipy's spherial Bessel routines. However,  if `scipy.special.spherical_jn`, `scipy.special.spherical_yn` are replaced by `scipy.special.jv`, `scipy.special.yv` (cylindrical Bessel) respectively, we get the lambdify solution. This is however wrong: According to the documentation,  `sympy.functions.special.bessel.jn`, `sympy.functions.special.bessel.yn` correspond to the **spherical** Bessel functions. 

An inspection of the lambdified expression confirms that indeed `sympy.functions.special.bessel.jn` is mapped to `jn` which eventually is mapped to  `scipy.special.jv` instead of  `scipy.special.spherical_jn`
```python
import inspect, numpy
lines = inspect.getsource(r_fun)
print(lines)
print(r_fun.__globals__['jn'])
numpy.info(r_fun.__globals__['jn'])
```
```
def _lambdifygenerated(n, k, r, rp):
    return k**2*(jn(n - 1, k*rp) - (n + 1)*jn(n, k*rp)/(k*rp))*(1j*(yn(n - 1, k*r) - (n + 1)*yn(n, k*r)/(k*r)) + jn(n - 1, k*r) - (n + 1)*jn(n, k*r)/(k*r))

<ufunc 'jv'>

### numpy.info returns the docstring of scipy.special.jv !

jv(x1, x2, /, out=None, *, where=True, casting='same_kind', order='K', dtype=None, subok=True[, signature, extobj])

jv(v, z, out=None)

Bessel function of the first kind of real order and complex argument.

Parameters
----------
v : array_like
    Order (float).
z : array_like
    Argument (float or complex).
out : ndarray, optional
    Optional output array for the function values
```

Perhaps this bug is due to the confusing naming convention, but as of now, apparently wrong results are returned. 
