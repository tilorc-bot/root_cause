# 9152: Solve does not (always) respect integers and primes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9152](https://github.com/sympy/sympy/issues/9152) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2015-03-16 |
| **Updated** | 2019-03-22 |

## Body

Suppose `n` is an integer and `p` is a prime. In the following case, `solve` respects both limitations, and the difference:

``` python
>>> solve(abs(n-2)-1)
[1, 3]
>>> solve(abs(p-2)-1)
[3]
```

but in the following case it does not:

``` python
>>> solve(2**n-3)
[log(3)/log(2)]
>>> solve(2**p-3)
[log(3)/log(2)]
```

