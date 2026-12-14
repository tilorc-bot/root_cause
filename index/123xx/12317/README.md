# 12317: Codegen : Fortran complex precision

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12317](https://github.com/sympy/sympy/issues/12317) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2017-03-15 |
| **Updated** | 2019-03-12 |

## Body

Following a discussion with @bjodah in #12307.

The `FCodePrinter` generates Fortran code by using double precision for real numbers.
However the complex numbers are written only with simple precision:
```python
In [5]: sp.fcode(1.0*sp.I)
Out[5]: '      cmplx(0,1.0d0)'
```
The same code could have been written in double precision for instance as
```fortran
cmplx(0, 1.0d0, kind(1d0))
```

It can lead to some inconsistencies. For instance, the following Fortran code returns `false`:
```fortran
sqrt(2d0) == abs(cmplx(0, sqrt(2d0)))
```
whereas the next one returns `true`:
```fortran
sqrt(2d0) == abs(cmplx(0, sqrt(2d0), kind(1d0)))
```

I suggest to replace all complex by double precision complex by default.
Letting the user control the precision could also be a nice future improvement.
