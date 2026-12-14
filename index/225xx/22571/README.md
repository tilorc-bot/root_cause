# 22571: Converting Range to FiniteSet?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22571](https://github.com/sympy/sympy/issues/22571) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2021-11-30 |
| **Updated** | 2021-12-01 |

## Body

Is it possible to convert a `Range` to a `FiniteSet`? If not, what would a suitable way be to do that, i.e., how should it be done?

For example, an `ImageSet` will evaluate for a `FiniteSet`, but not for a (finite) `Range`.

```
In [26]: imageset(Lambda(x, x**2), Range(2))
Out[26]: 
⎧ 2 │           ⎫
⎨x  │ x ∊ {0, 1}⎬
⎩   │           ⎭

In [27]: imageset(Lambda(x, x**2), FiniteSet(0, 1))
Out[27]: {0, 1}
```

Swapping these two if-statements (and making Range identify itself as a FiniteSet if it is iterable) works, but will also lead to that any Set operations with `Range` will result in a `FiniteSet` and these do not compare identically (although there may be a better way to do comparisons, but it is also quite convenient to keep a `Range` as a `Range` in some situations).
https://github.com/sympy/sympy/blob/c551272cdda6220c9fa237fa8b74dc56fd71875a/sympy/sets/fancysets.py#L497-L501
