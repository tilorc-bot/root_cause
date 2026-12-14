# 13280: Possible wrong result with integrate(x*exp(x)**x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13280](https://github.com/sympy/sympy/issues/13280) |
| **State** | open |
| **Labels** | `Wrong Result`, `integrals`, `integrals.risch` |
| **Opened** | 2017-09-08 |
| **Updated** | 2017-09-09 |

## Body

```
>>> integrate(x*exp(x)**x)
exp(x**2)/2
```

See the discussion at https://github.com/sympy/sympy/pull/13225#issuecomment-328142341. `exp(x)**x` is not the same as `exp(x**2)`, but the Risch algorithm converts them to one another. Basically, Risch assumes that `log(exp(x))` is equal to `x`, because it works algebraically. 

[Wolfram Alpha](https://www.wolframalpha.com/input/?i=integrate(x*exp(x)**x)&dataset=) gives 

```
(2 (E^x)^x + (Sqrt[Pi] Erfi[(x + Log[E^x])/2] (x - Log[E^x]))/E^((x - Log[E^x])^2/4))/4
```

I don't know how to work with the `erfi((x + log(exp(x)))/2)` term.  Can it be reduced somehow, so that it's the same as `exp(x**2)/2` up to a (piecewise) constant? 

If indeed this is wrong, then perhaps Risch should be more judicious about how it converts `log(exp(x))` to `x`, and bail rather than flattening the extension. This would be unfortunate, because some integrals rely on this (like `integrate(diff(x**x))`). 

If/when we have algebraic extension support we could perhaps adjoin `log(exp(x))` "=" `x` as a trivial algebraic extension to the tower, so that we can keep track of it from `x` separately. I actually don't know if that would work or not, but it would be an interesting thing to try once we get there. 
