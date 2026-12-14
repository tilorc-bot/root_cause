# 25268: Proposed new classes for sieve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25268](https://github.com/sympy/sympy/issues/25268) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-06-20 |
| **Updated** | 2023-06-20 |

## Body

Currently, `sympy.ntheory.generate.Sieve` has `totientrange` and `mobiusrange`. These functions compute the values of the totient and Mobius functions, respectively. If the intended purpose of `Sieve` is to provide a table of prime numbers, they should not be put together, since they only use the same algorithm of sieving. It is hard to imagine that someone who wants a table of primes would always want a table of totient or Mobius functions.

Therefore, we propose to separate the functions by eliminating `totientrange` and `mobiusrange` and creating a new class. two ideas are possible, and one or both may be adopted.

idea 1
```python

class TotientSieve:
    def extend(self, n):
        """ Extend the sieve to n
        """
        pass

    def __getitem__(self, n):
        """ Returns totient(n) using the sieve
        """
        pass

class MobiusSieve:
    def extend(self, n):
        """ Extend the sieve to n
        """
        pass

    def __getitem__(self, n):
        """ Returns mobius(n) using the sieve
        """
        pass

class FactorSieve:
    def extend(self, n):
        """ Extend the sieve to n
        """

    def __getitem__(self, n):
        """ Returns the smallest prime factor of n using the sieve
        """
        pass

# Add other algorithms using the sieve method as appropriate.
```

idea 2
```python
class FactorSieve:
    def extend(self, n):
        """ Extend the sieve to n
        """
        pass

    def __getitem__(self, n):
        """ Returns the smallest prime factor of n using the sieve
        """
        pass

    def factorint(self, n):
        """ Returns prime factorization of n using the sieve
        """
        pass

# When calculating totient
from sympy.ntheory import totient
factor_sieve = FactorSieve()
totient._from_factors(factor_sieve.factorint(n))
```

The totient and Mobius functions, which can be easily computed if the prime factorization is known, may have little advantage in allocating their own memory. On the other hand, if you do not need to know the prime factorization and only want to find the totient function, idea 1 is better.

In `sympy.ntheory.partitions_`, we have implemented our own prime factors and totient sieve, but this proposal would make it common.

