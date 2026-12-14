# 26014: [enhancement] Faster generation of Carmichael numbers in a given range

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26014](https://github.com/sympy/sympy/issues/26014) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2023-12-23 |
| **Updated** | 2023-12-28 |

## Body

I would like to propose a much faster algorithm for generating Carmichael numbers in a given range `[A,B]`, to be used inside the function `carmichael.find_carmichael_numbers_in_range(A,B)`.

![carmichael_numbers_with_k_prime_factors_in_range](https://github.com/sympy/sympy/assets/614513/515784da-9f97-46d2-ae25-036336fcc455)

Here's a public-domain implementation of the algorithm in Julia:

```julia
using Primes

const BIG = false      # true to use big integers

function big_prod(arr)
    BIG || return prod(arr)
    r = big(1)
    for n in (arr)
        r *= n
    end
    return r
end

# Generate all the Carmichael numbers with exactly k prime factors in range [A,B]
function k_carmichael_in_range(A, B, k)

    A = max(A, fld(big_prod(primes(prime(k+1))), 2))

    # Largest possible prime factor of Carmichael numbers <= B
    # Proof: By the Chinese Remainder Theorem, if n is a Carmichael number, then:
    #                n == p (mod p*(p-1)), where p is a prime factor of n
    #        therefore `n = p + j*p*(p-1)`, for some j >= 2. (j=1 gives p^2)
    #        With j=2, we have `2*p^2 - p <= n`, hence `p <= (1 + sqrt(8*n + 1))/4`.
    max_p = (1 + isqrt(8*B + 1))>>2

    terms = []

    F = function(m, L, lo, k)

        hi = round(Int64, fld(B, m)^(1/k))

        if (lo > hi)
            return nothing
        end

        if (k == 1)

            hi = min(hi, max_p)
            lo = round(Int64, max(lo, cld(A, m)))
            lo > hi && return nothing

            t = invmod(m, L)
            t > hi && return nothing

            while (t < lo)
                t += L
            end

            for p in t:L:hi
                if (isprime(p))
                    n = m*p
                    if ((n-1) % (p-1) == 0)
                        push!(terms, n)
                    end
                end
            end

            return nothing
        end

        for p in (primes(lo, hi))
            if (gcd(m, p-1) == 1)
                F(m*p, lcm(L, p-1), p+1, k-1)
            end
        end
    end

    F((BIG ? big(1) : 1), (BIG ? big(1) : 1), 3, k)

    return sort(terms)
end

# Generate all the Carmichael numbers in range [A,B]
function carmichael(A, B)
    k = 3
    terms = []
    while true

        # Stop when the lower-bound (`primorial(prime(k+1))/2`)  is greater than the upper-limit
        if (big_prod(primes(prime(k+1)))/2 > B)
            break
        end

        append!(terms, k_carmichael_in_range(A, B, k))
        k += 1
    end
    return sort(terms)
end

# Print the Carmichael numbers <= 10^6
println(carmichael(1, 10^6));

# Generates the sequence: https://oeis.org/A055553
for n in 1:10
    println([n, length(carmichael(1, 10^n))])
end
```

Performance: the above Julia implementation generates all the Carmichael numbers < 10^12 in under 20 seconds.
