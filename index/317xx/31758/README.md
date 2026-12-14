# 31758: Incorrect left-hand and two-sided limits of exp(atan(1/x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31758](https://github.com/sympy/sympy/issues/31758) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-13 |
| **Updated** | 2026-12-13 |

## Body


```python
from sympy import *
x = symbols('x')

print(limit(atan(1/x), x, 0, '-'))       # -pi/2
print(limit(exp(atan(1/x)), x, 0, '-'))  # exp(pi/2)
print(limit(exp(atan(1/x)), x, 0, '+-')) # exp(pi/2)
```

Since the exponential function is continuous, the second result should be `exp(-pi/2)`. The third call should raise `ValueError` because the left-hand and right-hand limits differ.

Another example is

```python
limit(exp(floor(x)), x, 0, '-')  # 1, should be exp(-1)
```

### Proposed fix

In [`exp._eval_as_leading_term`](https://github.com/sympy/sympy/blob/0e56a08d97dfbf19efe1c788a0aabe71c7a2fc25/sympy/functions/elementary/exponential.py#L552), the direction `cdir` is not passed on when computing the leading term of the exponent.

The following one-line change fixes both examples.

```diff
-        arg = self.args[0].cancel().as_leading_term(x, logx=logx)
+        arg = self.args[0].cancel().as_leading_term(x, logx=logx, cdir=cdir)
```

### Regression tests

```python
def test_exp_directional_limit():
    x = Symbol('x')
    f = exp(atan(1/x))
    assert limit(f, x, 0, '+') == exp(pi/2)
    assert limit(f, x, 0, '-') == exp(-pi/2)
    raises(ValueError, lambda: limit(f, x, 0, '+-'))
    assert limit(exp(floor(x)), x, 0, '-') == exp(-1)
```


