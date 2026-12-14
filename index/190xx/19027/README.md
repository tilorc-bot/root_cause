# 19027: Extend ntheory.digits for negative base

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19027](https://github.com/sympy/sympy/issues/19027) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2020-03-30 |
| **Updated** | 2020-03-30 |

## Body

https://en.wikipedia.org/wiki/Negative_base

The idea is, so far as sympy's `digits` allows only positive digits, it can be extended to negative base as well.
However, I think that the current design of `digits` doesn't allow such extension because it already reserves the first digit to be positive

```python3
def negabase_digits(n, b):
    digits = []
    while n:
        n, r = divmod(n, -b)
        if r < 0:
            n, r = n + 1, r + b
        digits.append(r)
    digits.reverse()
    return digits

negabase_digits(146, 3)
```

I see there were so many ways to represent negative integers

- Radix complement (Generalization of two's complement for binary numbers)
- Diminished Radix Complement (Generalization of one's complement for binary numbers)
- Magnitude-Sign representation (This can be closest to what ntheory.digits is using for now)
- Offset Radix 
- much more

So some people may be interested in refactoring the whole topic 
