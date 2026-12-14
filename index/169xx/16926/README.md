# 16926: should Max(n, log(n, 2)) return n if n is a positive integer?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16926](https://github.com/sympy/sympy/issues/16926) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2019-05-30 |
| **Updated** | 2022-04-02 |

## Body

Hello,

I had specified `n` is a positive integer but the following code does not work as expect.
```python
>>> n = Symbol('n', integer=True, positive=True)
>>> Max(n, log(n, 2))
```

will output:
```python
Max(n, log(n)/log(2))
```

after add `.rewrite(Piecewise)` after `Max`
```python
>>> Max(n, log(n, 2)).rewrite(Piecewise)
Piecewise((n, n >= log(n)/log(2)), (log(n)/log(2), True))
```

I think if `n` is a positive integer, `n` should always greater than `log(n, 2)`.

Any idea of this result??

and is there any way to make `Max(n, log(n, 2))` return `n`??
