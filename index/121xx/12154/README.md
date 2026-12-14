# 12154: Arithmetic and operations on "Complex Floats" do not evaluate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12154](https://github.com/sympy/sympy/issues/12154) |
| **State** | open |
| **Labels** | `floats` |
| **Opened** | 2017-02-11 |
| **Updated** | 2022-10-23 |

## Body

`nsolve` is newly improved and working with complex number---yah!

But AFACIT, `Float` has to be real so the output can be difficult to manipulate:
````
>>> nsolve(x**2 + 2, I)
1.4142135623730950488016887242097*I
>>> _**2     # good
-2.0000000000000000000000000000000

>>> r = nsolve(x**2 + 2, I + 3)
>>> r     # totally reasonable answer
1.9130012295142233784019624414955e-43 + 1.4142135623730950488016887242097*I
>>> r**2      # meh, not what I wanted
(1.9130012295142233784019624414955e-43 + 1.4142135623730950488016887242097*I)**2
````

Some other things work:
````
>>> 2*r
3.826002459028446756803924882991e-43 + 2.8284271247461900976033774484194*I

>>> sin(r)
4.1668678218998600420038351723665e-43 + 1.9350668221743566531843597473202*I
````

Some do not:
````
>>> (3+4*I) * r
(1.9130012295142233784019624414955e-43 + 1.4142135623730950488016887242097*I)*(3 + 4*I)

>>> (4*I) * r
Out[68]: 4*I*(1.9130012295142233784019624414955e-43 + 1.4142135623730950488016887242097*I)

>>> sqrt(r)
Out[69]: sqrt(1.9130012295142233784019624414955e-43 + 1.4142135623730950488016887242097*I)
````

Maybe this is just #6071 but that one is all mixed up about `1j` versus `1*I` whereas what I'm talking about here is just the behaviour of `Float(...) + Float(...)*I`.

Sympy 1.0 has the same problems, so its not a regression.
