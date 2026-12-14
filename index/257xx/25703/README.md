# 25703: Issue with piecewise log functions in Sympy->Cupy lambdify chain

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25703](https://github.com/sympy/sympy/issues/25703) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-09-19 |
| **Updated** | 2023-09-22 |

## Body

Hi,

For what I'm working on, I need to get arbitrary functions from sympy expressions, which are almost always piecewise in nature and contain logarithms.

For most "normal" functions, converting this to a cupy function using sympy.lambdify(args, expr, "cupy") works as intended, but for piecewise logarithmic functions, there's a disconnect between sympy and cupy. For non-logarithmic piecewise functions, errors aren't thrown when using cupy.fuse, but the generated kernel does not respect the piecewise condition.

Attached is a minimal example showing intended behavior (targeting "math" in sympy, single computation only), and two attempts at getting this to work in cupy, one using cupy.fuse, one simply targeting cupy with sympy's lambdify. Additionally, an example showing how a non-logarithmic piecewise function returns a result, but ignores the piecewise condition.

This issue is mostly copied from here: https://github.com/cupy/cupy/issues/7872 as im not sure which library the issue pertains to more.

To reproduce:

```py
import sympy as sp
import cupy as cp

x = sp.var("x")
expr = sp.Piecewise(
    (x*sp.log(x), x > 1e-12),
    ( 0, True)
)
math_ufunc = sp.lambdify(x, expr, "math")

print(math_ufunc(2))
print(math_ufunc(-0.1))
```
1.3862943611198906
0

```py
cp_fused_ufunc = cp.fuse(math_ufunc)
arr = cp.array([2, -0.1])
print(cp_fused_ufunc(arr))
```
---------------------------------------------------------------------------
Exception                                 Traceback (most recent call last)
File cupy/_core/fusion.pyx:891, in cupy._core.fusion.Fusion.__call__()

File cupy/_core/fusion.pyx:732, in cupy._core.fusion._FusionHistory.get_fusion()

File <lambdifygenerated-15>:2, in _lambdifygenerated(x)
      1 def _lambdifygenerated(x):
----> 2     return ((x*log(x)) if (x > 1.0e-12) else (0))

File cupy/_core/fusion.pyx:294, in cupy._core.fusion._FusionVarScalar.__bool__()

Exception: Can't cast to bool

During handling of the above exception, another exception occurred:

TypeError                                 Traceback (most recent call last)
Cell In[21], line 3
      1 cp_fused_ufunc = cp.fuse(math_ufunc)
      2 arr = cp.array([2, -0.1])
----> 3 print(cp_fused_ufunc(arr))

File cupy/_core/fusion.pyx:897, in cupy._core.fusion.Fusion.__call__()

File cupy/_core/new_fusion.pyx:157, in cupy._core.new_fusion.Fusion.__call__()

File cupy/_core/new_fusion.pyx:28, in cupy._core.new_fusion._get_fused_kernel()

File cupy/_core/_fusion_trace.pyx:592, in cupy._core._fusion_trace.trace()

File cupy/_core/_fusion_trace.pyx:534, in cupy._core._fusion_trace.TraceImpl.trace()

File <lambdifygenerated-15>:2, in _lambdifygenerated(x)
      1 def _lambdifygenerated(x):
----> 2     return ((x*log(x)) if (x > 1.0e-12) else (0))

TypeError: must be real number, not _ArrayProxy

```py
import sympy as sp
import cupy as cp

x = sp.var("x")
expr = sp.Piecewise(
    (x*sp.log(x), x > 1e-12),
    ( 0, True)
)
func = sp.lambdify(x, expr, "cupy")

arr = cp.array([2, -0.1])

print(func(arr))
```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[12], line 13
      9 func = sp.lambdify(x, expr, "cupy")
     11 arr = cp.array([2, -0.1])
---> 13 print(func(arr))

File <lambdifygenerated-9>:2, in _lambdifygenerated(x)
      1 def _lambdifygenerated(x):
----> 2     return select([greater(x, 1.0e-12),True], [x*log(x),0], default=nan)

File ~/[path]/[to]/cupy/_indexing/indexing.py:197, in select(condlist, choicelist, default)
    195 for i in range(len(choicelist)):
    196     if not isinstance(choicelist[i], cupy.ndarray):
--> 197         raise TypeError("choicelist only accepts lists of cupy ndarrays")
    198     cond = condlist[i]
    199     if cond.dtype.type is not cupy.bool_:

TypeError: choicelist only accepts lists of cupy ndarrays

```py
import sympy as sp
import cupy as cp

x = sp.var("x")
expr = sp.Piecewise(
    (2*x, x > 1e-12),
    ( 0, True)
)
simple_ufunc = sp.lambdify(x, expr, "math")
print(simple_ufunc(2.))
print(simple_ufunc(-0.1))

cp_simple_ufunc = cp.fuse(simple_ufunc)
arr = cp.array([2., -0.1])
print(cp_simple_ufunc(arr))
```
4.0
0
[ 4.  -0.2]
