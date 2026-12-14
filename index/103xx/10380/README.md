# 10380: evalf()/n() doesn't propagate correctly into functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10380](https://github.com/sympy/sympy/issues/10380) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2016-01-10 |
| **Updated** | 2021-11-19 |

## Body

`evalf()` (also known as `n()`) does not propagate correctly into some functions when the argument contais a symbol and we try to evaluate to float.

See this example using `exp()` and `sqrt()`:

```
>>> exp(t*(sqrt(4486721667889771416584794241657)/35184372088832)).n()
exp(sqrt(4486721667889771416584794241657)*t/35184372088832)
```

Expected result would be like:

```
>>> exp(t*(sqrt(4486721667889771416584794241657).n()/35184372088832))
exp(60.2025323387646*t)
```

Test without the symbol:

```
>>> exp((sqrt(4486721667889771416584794241657)/35184372088832)).n()
1.39838768714266e+26
```

I don't understand the internals enough to make good use of `n(verbose=True)`. The debug messages are long in some cases, and I didn't paste them here to avoid bloat, but they might help someone who does understand them.

