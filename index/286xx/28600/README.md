# 28600: Feature Request: Random "pre-factored" numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28600](https://github.com/sympy/sympy/issues/28600) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2025-11-15 |
| **Updated** | 2026-01-21 |

## Body

I would like it if there were a SymPy function to return the prime factorization of a random integer between 1 and N. This would have been convenient for me in my use of SymPy, as I was using it in a side project where I was investigating factorizations of large numbers.

Obtaining such a factorization by sampling a random number and then factoring takes expected time exponential in `log(N)`, but there are more clever methods that accomplish the task in expected polynomial time. For example, [this](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/2003-Generating_Random_Factored_Numbers_Easily-SODA.pdf) very short note presents one algorithm for this, which I wrote a Python snippet for here (a more complicated but more efficient procedure can apparently be found in the references).

```py
def sample_prefactored_integer_propto_inverse(n, factor_lower_bound=1):
    while True:
        sequence = []
        product = 1
        s = random.randint(1, n)
        while s > factor_lower_bound:
            if sympy.isprime(s):
                sequence.append(s)
                product *= s
            s = random.randint(1, s)
            if product > n:
                break
        if product <= n:
            return product, sequence


def sample_prefactored_integer(n, factor_lower_bound=1):
    while True:
        # sample a product and sequence proportional to 1/r
        product, sequence = sample_prefactored_integer_propto_inverse(
            n, factor_lower_bound
        )
        # rejection sample
        if random.randint(1, n) <= product:
            return product, sequence
```

Would this be appropriate for SymPy?
