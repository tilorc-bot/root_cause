# 27765: Sum(log(1 + 1/(r*(r + 2)))*log(r, 2), (r, 1, oo)).evalf() is too slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27765](https://github.com/sympy/sympy/issues/27765) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-14 |
| **Updated** | 2025-03-15 |

## Body

Consider the following sum

```py
r = symbols('r')
khinchin = Sum(log(1 + 1/(r*(r + 2)))*log(r, 2), (r, 1, oo))
```

```py
In [4]: %time khinchin.evalf(20)
CPU times: user 1.85 s, sys: 7.68 ms, total: 1.86 s
Wall time: 1.86 s
Out[4]: 0.98784905683381078958
```

```py
In [5]: %time khinchin.evalf(25)
CPU times: user 7.35 s, sys: 157 ms, total: 7.51 s
Wall time: 7.51 s
Out[5]: 0.9878490568338107896684278
```

```py
In [4]: %time khinchin.evalf(30)
CPU times: user 34 s, sys: 533 ms, total: 34.6 s
Wall time: 34.6 s
Out[4]: 0.987849056833810789669254727147
```

Virtually all the time is spend computing derivative terms in the `euler_maclauren` method here https://github.com/sympy/sympy/blob/1ae71856a825b29083f12af24040101bb6ca2926/sympy/concrete/summations.py#L802

The derivative terms in this case are odd order derivatives of the summand, which are computed in sequence (up to order 13 for ndigits=30). 

**:warning:WARNING:warning:: These derivative calculations are cached, so be very careful timing this. You always need to restart the interpreter and time a fresh session. If you run more than one `evalf` in the same session, the second one will be much faster than it is supposed to be.**

I don't know how to make this faster. The `simplify=False` already speeds things up quite a bit compared to the same code without it. I think we just need a faster derivative algorithm. @moorepants didn't you at some point have a much faster derivative algorithm that you were using in the mechanics code? 

And more likely, we could also just use a faster evalf method in general for sums. It isn't clear to me why we are using sympy code at all here, instead of mpmath. But the derivatives need to be made faster too, regardless. 
