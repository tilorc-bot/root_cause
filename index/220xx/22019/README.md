# 22019: is_extended_real = False does not lead to is_complex = True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22019](https://github.com/sympy/sympy/issues/22019) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2021-09-04 |
| **Updated** | 2021-09-04 |

## Body

In #13396 the solution obtained is:

`Union(FiniteSet(0), Intersection(FiniteSet(sqrt(-x**2 + zoo), -sqrt(-x**2 + zoo)), Reals))`

Now, one could think that `sqrt(-x**2 + zoo)` is a non-real value and the intersection in the second part of the union is empty.

```
In [8]: x = Symbol('x')

In [9]: print(zoo.is_extended_real)
False

In [10]: print((x**2+zoo).is_extended_real)
None

In [11]: print((x**2+zoo).is_complex)
None

In [12]: print((x**2+zoo).is_finite)
None

In [13]: x = Symbol('x', extended_real=True)

In [14]: print((x**2+zoo).is_extended_real)
False

In [15]: print((x**2+zoo).is_complex)
None
```

So if x is extended `x**2 + zoo` is not extended real, but also not complex. Although if x does not have any assumptions, it is not known if `x**2 + zoo` is real or not.

Also, for `sqrt`, there are no assumptions of if the expression is real or not. (Is there any case where `sqrt(x**2 + zoo)` will be real?)

The following results are also a bit "interesting":
```
In [21]: print((oo+zoo).is_extended_real)
None

In [22]: print((zoo+zoo).is_extended_real)
None

In [23]: print((oo+oo).is_extended_real)
False
```

So the sum of "real" infinity is not real, but the sum of complex infinity cannot be determined to be real or not. This comes from `oo+oo == oo`, but `zoo + zoo == NaN`.

To me it seems like it `zoo` is involved and/or `is_real` is False, `is_complex` should be `True`. Is this the time to introduce `is_extended_complex`?

