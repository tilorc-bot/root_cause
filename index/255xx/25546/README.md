# 25546: Efficient Sieve.primerange(a,b)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25546](https://github.com/sympy/sympy/issues/25546) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-18 |
| **Updated** | 2023-08-22 |

## Body

For `Sieve.primerange(a,b)`, only primes up to sqrt(b) are needed to mark off primes in range. It looks like this is implemented in `_primerange`, so why does it call `self.extend(b)`? 
