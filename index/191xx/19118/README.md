# 19118: Generating first n prime numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19118](https://github.com/sympy/sympy/issues/19118) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2020-04-13 |
| **Updated** | 2022-06-04 |

## Body

In the `ntheory.generate` module, there seems to be no straightforward way to generate **the first _n_** primes, equivalent to `primerange(2, prime(n) + 1)`.

In contrast, the `primorial()` function supports computing the product of first _n_ primes as well as the product of primes less than or equal to _n_.
