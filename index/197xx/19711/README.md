# 19711: Complex result after the division of real numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19711](https://github.com/sympy/sympy/issues/19711) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-07-05 |
| **Updated** | 2020-07-11 |

## Body

Using sympy 1.6.1 I got a weird behavior which I can't mathematicaly explain.
I execute next piece of code:

```
import sympy as smp
m = smp.Symbol('m', positive=True)

print( smp.im(1 / smp.sqrt(smp.Abs( -m     ) ) ) )
print( smp.im(1 / smp.sqrt(smp.Abs( -m + 1 ) ) ) )
```

and get a result:

```
0
-sin(atan2(0, Abs(m - 1))/2)/sqrt(Abs(m - 1))
```

Suddenly the second case is a complex number, but both numerator and denumerator are real.
We can see it:

`print(smp.im(smp.sqrt(smp.Abs(-m + 1))))`

`0`

Can I fix this behavior to get a result of devision as a real number?
