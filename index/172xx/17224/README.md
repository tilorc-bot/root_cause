# 17224: Add finite assumptions to Symbol by default

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17224](https://github.com/sympy/sympy/issues/17224) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-07-18 |
| **Updated** | 2021-06-02 |

## Body

Currently a symbol defined with no assumptions e.g. `Symbol('x')` is not assumed to be finite:
```julia
In [34]: x = Symbol('x')

In [35]: print(x.is_finite)
None
```
Pow.is_zero correctly handles this:
```julia
In [42]: m = Mul(0, x, evaluate=False)

In [43]: m
Out[43]: 0⋅x

In [44]: print(m.is_zero)
None
```
However:
```julia
In [45]: m.doit()
Out[45]: 0

In [46]: 0*x
Out[46]: 0
```
Note that if x is *explicitly* declared as infinite then we get:
```julia
In [41]: 0*Symbol('x', infinite=True)
Out[41]: nan
```
There is a contradiction here. Treating the assumptions strictly as defined `0*x` should not evaluate with default assumptions on x. That seems too painful to contemplate changing though.

It seems to me that the assumption that an arbitrary symbol is finite is baked in here and probably some other places. Rather than change that I propose to add `finite=True` by default for a Symbol. Then `0*x -> 0` can be formally correct except when someone goes out of their way to define a possibly infinite symbol.
