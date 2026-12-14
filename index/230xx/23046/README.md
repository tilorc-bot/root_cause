# 23046: throwing away small terms can accumulate into arbitrarily large errors in sp.Add

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23046](https://github.com/sympy/sympy/issues/23046) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2022-02-08 |
| **Updated** | 2022-02-17 |

## Body

While looking over the code for sympy addition, I noticed there was [an approximation](https://github.com/sympy/sympy/blob/master/sympy/core/evalf.py#L556) where it drops small terms when they are added to large terms, but that it doesn't take into account the number of terms that are dropped, and this seemed like it could accumulate into an arbitrarily inaccurate result. Here is an example

Concretely, it takes a large integer (`large_value = pow(2, 10)`) and adds 1 to it many times (`n_terms = large_value * 100`), so that the correct sum is `large_value + n_terms = 103424`.

Because sympy doesn't account for the possibility of small terms accumulating, the actual result is just large_value, even though this can be arbitrarily smaller than the correct sum (about a factor of 100 in this example).

I think a simple fix would be to account for the number of terms when deciding the threshold for how small a term needs to be to be dropped, so that, even if all of terms other than the large term being considered where at the threshold (and had the the same sign), the total error would be small enough that it is still okay to drop them.

Example:

```
import sympy as sp

def re_to_float(re):
    sign, man, exp, bc = re
    return [1, -1][sign] * man * pow(2, exp)

prec = 1  # Using only 1 bit of precision so it runs faster, but should work for higher precisions, by increasing large_value
large_value = pow(2, 10)
n_terms = large_value * 100

x = sp.symbols("x")
large = sp.Integer(large_value)
small_terms = [sp.Integer(1) for _ in range(n_terms)]
expr = sp.Add(large, *small_terms, evaluate=False).  # with evaluate=True, sp.Add simplifies the input to sp.Integer(103224)
# This works without evaluate=False, but is slower
# small_terms = [sp.Sum(1, (x, i, i)) for i in range(n_terms)]  # each term is equal to 1
# expr = sp.Add(large, *small_terms)

large_re, _, _, _ = sp.core.evalf.evalf(large, prec=prec, options={"strict": True})
sum_re, _, _, _ = sp.core.evalf.evalf(expr, prec=prec, options={"strict": True})
print(f"large_re: {re_to_float(large_re)}")
print(f"sum_re: {re_to_float(sum_re)}")
```
This prints
```
1024
1024
```

The expected result is
```
1024
65536
```
where 65536 is the nearest power of 2 to the exact answer of 103424

EDIT: Fixed typo
