# 27509: Comprehensive overhaul of `factorint`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27509](https://github.com/sympy/sympy/issues/27509) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2025-01-25 |
| **Updated** | 2026-01-15 |

## Body

## Introduction
`sympy.ntheory.factor_.factorint` is a function that performs integer factorization. Although there are several issues with its implementation, fundamental changes have been avoided due to its complexity. In this document, I aim to organize the existing problems and explore potential improvements in its implementation.

## Issues
### Factors contributing to slow performance
#### Recursive execution
Every time a factor is found, `factorint` is recursively called. This is a natural implementation since non-prime factors need to be further decomposed. However, since trial division is performed repeatedly, unnecessary computations occur.

#### Inadequate parameters for Pollard's rho algorithm
When executing `pollard_rho`, specific parameters are used. However, when called from `factorint`, these parameters are fixed, leading to redundant computations.

#### Selection of algorithms
When using multiple factorization algorithms, the choice of parameters has not been sufficiently considered. This has led to issues such as the one reported in #27424 .

### Potential for incorrect answers
The `use_*` options allow users to specify which factorization algorithms to use. However, the implementation does not properly handle cases where certain algorithms are disabled. For example, if only ECM is enabled, incorrect results may be returned.

### Options
When `verbose=True`, log output is printed using `print`, but using a logger would be a better approach. In the first place, it is questionable whether a logging feature is necessary.

An option to yield factors as they are found would be useful in cases like checking whether a number is square-free (see #27271).

Although the `limit` option has its use cases, it unnecessarily complicates the implementation.

### Potential for speedup
`flint.factor` is a factorization function provided by `python-flint`. Generally, `flint` functions are faster, so if `flint` is installed, it should be used. Similar external functions in SymPy are grouped under `sympy.external.gmpy`, and following this approach would maintain consistency. However, this would require moving many factorization-related functions to `sympy.external`, which is undesirable since they are used by other `ntheory` functions. Therefore, if `flint.factor` is to be incorporated, it should be called within the `factorint` function.

## Implementation sketch
### Initial trial division
Initially, trial division using very small primes is performed. This should be executed even if `use_trial` is set to `False`, ensuring that algorithms relying on odd-numbered inputs can operate correctly. The threshold for this needs to be determined.

### Trial division for small `n`
When `n` is small (e.g., `n < 2**32`), simple trial division is often faster than running more sophisticated factorization algorithms. The exact threshold needs further evaluation.

### Managing unfactored numbers
Numbers that are not yet fully factored will be managed using a structure like `unfactored: list[tuple[int, int]]`. This tracks expressions of the form $m_1^{e_1} m_2^{e_2} \cdots m_k^{e_k}$, where each $m_i$ is neither prime nor a perfect power. This approach avoids recursive calls and redundant computations.

### Main loop
#### T-level
A metric known as the t-level is used to measure the progress of ECM. If a factor of size $2^t$ exists, it should be found with a probability of $1 - e^{-1}$. This metric is based on empirical evidence rather than theoretical foundations. Similarly, the t-level can be known by experimentation with the p-1 and rho methods. Using t-level, the progress of different algorithms can be evaluated using the same indicator.

For reference: [OEIS - T-Levels](https://oeis.org/wiki/OEIS_sequences_needing_factors#T-levels)

#### ECM parameters
It is likely best to use empirically known parameters.

For reference: [Choosing the Best Parameters for ECM](https://www.rieselprime.de/ziki/Elliptic_curve_method#Choosing_the_best_parameters_for_ECM)

#### Prioritization
By comparing the t-levels of p-1, rho, and ECM, the next parameters to test can be determined. However, execution time must also be considered when choosing which algorithm to use. At this stage, I do not have a clear idea of the best approach for this.

### Pseudocode
```python
import copy
import math
from dataclasses import dataclass
from heapq import heappush, heappop
from sympy.external.gmpy import GROUND_TYPES, remove
from sympy.ntheory.factor_ import _perfect_power, factor_cache
from sympy.ntheory.generate import sieve, primerange
from sympy.ntheory.primetest import isprime


@dataclass(slots=True) # python 3.10
class Unfactored:
    n: int
    e: int = 1
    pm1_param: int = 2
    rho_param: tuple[int, int, int, int, int] = (2, 1, 2, 2, 0)
    t_pm1: float = 0
    t_rho: float = 0
    t_ecm: float = 0

    @property
    def t(self):
        return max(self.t_pm1, self.t_rho, self.t_ecm)

    def __lt__(self, other):
        return self.t < other.t

    def check_termination(self, next_p=2, check_prime=False):
        if ret := _perfect_power(self.n, next_p):
            self.n = ret[0]
            self.e *= ret[1]
            return self.n < next_p**2 or isprime(self.n)
        return check_prime and (self.n < next_p**2 or isprime(self.n))

    def copy(self, n=None, e=None):
        c = copy.copy(self)
        if n is not None:
            c.n = n
        if e is not None:
            c.e = e
        return c

    def devide(self, factor):
        v = self.copy(factor)
        e = 1
        self.n //= factor
        while not self.n % factor:
            self.n //= factor
            e += 1
        v.e *= e

        coprime_list = [self]
        queue = [v]
        while queue:
            v = queue.pop()
            for u in coprime_list:
                g = math.gcd(u.n, v.n)
                if g == 1:
                    continue
                u.n //= g
                v.n //= g
                queue.append(u.copy(g, u.e + v.e))
            if v.n != 1:
                coprime_list.append(v)
        return [u for u in coprime_list if u.n != 1]


def rho(u: Unfactored, t: float):
    CONT_NUM = 128
    s, a, U, V, c = u.rho_param
    n = u.n
    # t = 2*log2(k) - 0.35
    c_ = int(2**((t - 14 + 0.35)/2))

    while c < c_:
        t = 1
        prev = U, V
        for _ in range(CONT_NUM):
            U = pow(U, 2, n) + a
            V = pow(pow(V, 2, n) + a, 2, n) + a
            t = t*(U - V) % n
        c += 1
        g = math.gcd(t, n)
        if g == 1:
            continue
        if g != n:
            return g
        U, V = prev
        for _ in range(CONT_NUM):
            U = pow(U, 2, n) + a
            V = pow(pow(V, 2, n) + a, 2, n) + a
            g = math.gcd(U - V, n)
            if g == 1:
                continue
            if g != n:
                return g
            break
        # If it fails, use another parameter
        s += 1
        a += 1
        U = V = s
        c = 0
    u.rho_param = s, a, U, V, c
    u.t_rho = 2*math.log2(c) + 14 - 0.35 # 14 = 2*math.log2(COUNT_NUM)


def pm1(u: Unfactored, B):
    sieve.extend(B)
    n = u.n
    aM = u.pm1_param
    for p in primerange(2, B + 1):
        e = int(math.log(B, p))
        aM = pow(aM, pow(p, e), n)
    if 1 < (g := math.gcd(aM - 1, n)) < n:
        return g

    # stage 2
    it = primerange(B + 1, 100*B)
    diff_dict = {}
    prev = next(it)
    q = pow(aM, prev, n)
    Q = q - 1
    for p in it:
        d = p - prev
        if d not in diff_dict:
            diff_dict[d] = pow(aM, d, n)
        q = q*diff_dict[d] % n
        # assert pow(aM, p, n) == q
        Q = Q*(q - 1) % n
        prev = p
    if 1 < (g := math.gcd(Q, n)) < n:
        return g
    u.pm1_param += 1


def factorint(n):
    factors = {}
    if n < 0:
        n *= -1
        factors[-1] = 1
    if n == 1:
        return factors

    # Trial factoring by small numbers
    TF_SMALL_LIMIT = 2**15
    sieve.extend(TF_SMALL_LIMIT)
    for p in primerange(2, TF_SMALL_LIMIT):
        if not n % p:
            n //= p
            e = 1
            while not n % p:
                n //= p
                e += 1
                if e == 20:
                    n, m = remove(n, p)
                    e += m
                    break
            factors[p] = e
        if n < p**2:
            if n != 1:
                factors[n] = 1
            return factors
    next_p = 32771 # = nextprime(TF_SMALL_LIMIT)

    # Check if it exists in the cache
    while p := factor_cache.get(n):
        n, e = remove(n, p)
        factors[int(p)] = int(e)
    if n < next_p**2 or isprime(n):
        if n != 1:
            factors[n] = 1
        return factors

    # flint
    if GROUND_TYPES == 'flint':
        from flint import fmpz
        factors |= dict(fmpz(n).factor())
        return factors

    # If n is small, perform factorization using only trial division
    N_SMALL_LIMIT = 2**17
    if n < N_SMALL_LIMIT**2:
        for p in primerange(next_p, N_SMALL_LIMIT):
            if not n % p:
                n //= p
                e = 1
                while not n % p:
                    n //= p
                    e += 1
                    if e == 20:
                        n, m = remove(n, p)
                        e += m
                        break
                factor[p] = e
            if n < p**2:
                if n != 1:
                    factors[n] = 1
                return factors

    u = Unfactored(n)
    if u.check_termination(next_p, check_prime=False):
        factors[u.n] = u.e
        return factors
    unfactored_heap = []
    heappush(unfactored_heap, u)
    while unfactored_heap:
        u = heappop(unfactored_heap)
        # execute pm1 or rho or ecm
        # TODO: How to select algorithms and parameters
        factor = ... # pm1, rho, ecm
        if factor is None:
            heappush(unfactored_heap, u)
            continue
        for v in u.devide(factor):
            if v.check_termination(next_p, check_prime=True):
                factors[v.n] = v.e
            else:
                heappush(unfactored_heap, v)
    return factors
```

## Conclusion
Many aspects of this sketch are speculative, and practical implementation may reveal that some ideas are unfeasible. Thus, revisions will likely be necessary. In fact, my thoughts on this topic are still quite unorganized. Given these circumstances, it will likely take some time before `factorint` can actually be overhauled.
