# 26999: InverseLaplaceTransform not defined

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26999](https://github.com/sympy/sympy/issues/26999) |
| **State** | open |
| **Labels** | `integrals.transforms`, `utilities.lambdify` |
| **Opened** | 2024-08-26 |
| **Updated** | 2024-10-01 |

## Body

I am attempting to lambdaify a inverse laplace transform. Is this not possible?

```
File <lambdifygenerated-1>:2, in _lambdifygenerated(time, white_noise)
      1 def _lambdifygenerated(time, white_noise):
----> 2     return 120.0*time*select([less(time, 0),equal(time, 0),True], [0,1/2,1], default=nan) - 2.0*InverseLaplaceTransform(300*pi*LaplaceTransform(floor(60*time + 0.5), time, laplace_var_s)/(laplace_var_s + 300*pi), laplace_var_s, time, None_1508566) - 0.4*select([less(time, 0),equal(time, 0),True], [0,1/2,1], default=nan)/pi + 0.4*exp(-300*pi*time)*select([less(time, 0),equal(time, 0),True], [0,1/2,1], default=nan)/pi

NameError: name 'InverseLaplaceTransform' is not defined
```
