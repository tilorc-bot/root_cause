# 17233: simplify expression seems convoluted

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17233](https://github.com/sympy/sympy/issues/17233) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-07-20 |
| **Updated** | 2019-07-21 |

## Body

Maybe not really an issue but I'm trying to understand a couple of things.
We have the following normal density function
```
>>> numerator = symp.exp( -(x - mu)**2/(2*sigma**2))
>>> numerator
exp(-(-mu + x)**2/(2*sigma**2))

>>> denominator = symp.sqrt(2*symp.pi) * sigma**2
>>> denominator
sqrt(2)*sqrt(pi)*sigma**2
```

And now we want the derivative w.r.t. `mu`
```
>>> symp.diff(numerator/denominator, mu)
-sqrt(2)*(2*mu - 2*x)*exp(-(-mu + x)**2/(2*sigma**2))/(4*sqrt(pi)*sigma**4)
```

Now if we simplify the above result we get this
```
>>> symp.simplify(result)
sqrt(2)*(-mu + x)*exp(-(mu - x)**2/(2*sigma**2))/(2*sqrt(pi)*sigma**4)
```

Here's the rearrangement and further simplification of the above simplify operation of the derivative of the normal density function on wolfram alpha.

![image](https://user-images.githubusercontent.com/2902390/61579481-7a7d7180-aafd-11e9-8f89-994908f99a7f.png)

Why don't we get the exact result shown in the wolfram picture after the simplify operation?


