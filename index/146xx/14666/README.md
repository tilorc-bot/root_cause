# 14666: divisor_sigma becomes sluggish over a range of values

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14666](https://github.com/sympy/sympy/issues/14666) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2018-04-27 |
| **Updated** | 2019-02-10 |

## Body

I was delighted to find sympy has a built-in `divisor_sigma` function as I had previously been using the following (which still uses sympy's `factorint`):

```python
from sympy.ntheory import divisor_sigma
from sympy.ntheory import factorint

def sum_divisors(n):
    divisor_sum = 1
    factors = factorint(n)

    for factor,power in factors.items():
        temp = 0
        for ex in range(power+1):
            temp += pow(factor, ex)
        divisor_sum *= temp
    return divisor_sum
```

So when I found about the built-in function I was eager to delete my code and get some speedup in my program and on first glance the built-in version seemed several orders of magnitude faster than my previous implementation. Yet actually including it in my code made things much slower. I have narrowed it down to the simple results shown below:

![image](https://user-images.githubusercontent.com/8939851/39373269-f79a0942-4a3e-11e8-9446-c14ff662fb74.png)

The built-in function is orders of magnitude faster for any particular value, but if called over a range of values is orders of magnitude slower. And for larger ranges it starts to become completely unusable:

![image](https://user-images.githubusercontent.com/8939851/39373611-02810cce-4a40-11e8-867e-ddbb72df3595.png)

What could possibly be causing this and how could it be fixed? Thanks :)
