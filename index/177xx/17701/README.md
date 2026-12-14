# 17701: Make infinities absorb all finite terms regardless of `arg`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17701](https://github.com/sympy/sympy/issues/17701) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-10-05 |
| **Updated** | 2019-10-06 |

## Body

See the discussion in #17535

> We should probably have `oo + a -> oo` for any finite `a`, real or not.

That would simplify handling of infinities since it means that they are all simply characterised by their arg/sign.

It looks Wolfram does this:
https://www.wolframalpha.com/input/?i=oo%2Bsqrt%28-1%29

It's also consistent with what limit does here:
```julia
In [16]: limit(x + I*x*2, x, oo)                                                                                                  
Out[16]: ∞⋅sign(1 + 2⋅ⅈ)

In [17]: limit(x + I*x**2, x, oo)                                                                                                 
Out[17]: ∞⋅ⅈ
```

I guess it would be straight-forward to implement in `Add.flatten()`:

1. If any infinite term is encountered all finite terms are dropped.
2. If 2 or more infinities are encountered then either
2a. They all have the same (non-nan) sign and the result is of the form `sign(a)*oo` for some finite a
2b. There are infinities of different sign or nan-sign (e.g. zoo) and the result is nan.

Also `Mul.flatten()` could normalise the coefficient in `a*oo` to `sign(a)*oo` (which still gives nan if a is zero).

Then we would have (for finite complex a and b):
```
a+b*oo    ->  sign(b)*oo
a*oo + b*oo    -> sign(a)*oo (sign(a)==sign(b)) or nan (sign(a)!=sign(b)) or unevaluated
zoo + oo -> zoo
a*zoo -> zoo (a!=0) or nan (a==0) or sign(a)*zoo
a*zoo + b*zoo -> nan
```
If we also used Piecewise we could make it so that evaluated Adds never have infinities.

Then `Eq` can just do:
```
    if lhs.is_infinite and rhs.is_infinite:
        val = fuzzy_bool(Eq(arg(lhs), arg(rhs))
        if val is not None:
            return S(val)
```
except that this will fail for zoo since `arg(zoo)=nan` and `Eq(nan, nan)->False`. Specifically `Eq(zoo, zoo)` will be handled further up since `zoo==zoo` will be checked but there are other cases like `Eq(zoo, 1/(cos(x)**2+sin(x)**2-1))` to be handled.

I wonder given all the above whether it makes sense to have `arg(zoo)` give:
```
In [17]: AccumBounds(0, 2*pi)       # arg(zoo)                                                                                              
Out[17]: <0, 2⋅π>
```
Then `Eq(inf1, inf2)` is simply equivalent to `Eq(arg(inf1), arg(inf2))`.

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/pull/17535#issuecomment-529397859_
