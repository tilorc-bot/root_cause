# 13912: How should re, im, and arg work on polar numbers?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13912](https://github.com/sympy/sympy/issues/13912) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-01-13 |
| **Updated** | 2019-02-27 |

## Body

After sorting out `Abs(exp_polar(...))` in #13906 I decided to look at `arg` next, and wasn't happy with the outcome:
```
>>> arg(exp_polar(4*pi*I))
-I*log((re(exp_polar(4*I*pi)) + I*im(exp_polar(4*I*pi)))/sqrt(re(exp_polar(4*I*pi))**2 + im(exp_polar(4*I*pi))**2))
```
I understand that for ordinary complex numbers  `arg` is the principal branch, valued in (-pi, pi]. But how should it behave with polar numbers? 

For comparison, I considered `log` because it's closely related. For ordinary complex numbers, `log` is also the principal branch, so `arg(z) = im(log(z))` holds for all complex z. For polar numbers, log is unbranched, so `log(exp_polar(w))` is always w. 

Combining the above, it seems that arg(exp_polar(w)) should be im(w). This means that `arg(exp_polar(w))` should be identical to `unbranched_argument(w)` and probably just defer to the latter for implementation whenever the argument is polar. Is this reasonable? 

Second, what about re and im that appeared above?
```
>>> re(exp_polar(4*pi*I))
re(exp_polar(4*I*pi))
>>> im(exp_polar(4*pi*I))
im(exp_polar(4*I*pi))
```
In the docstring of these functions I see that they are

> unbranched = True  # implicitely works on the projection to C

According to this, `re(z)` should call `unpolarify` on its argument when it's polar.  Is this reasonable? 

(This still leaves aside the sums like `(1+exp_polar(I*pi))` for which `is_polar` returns None. These are weird objects and I'd rather not evaluate anything on them right now.)
