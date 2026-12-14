# 25198: Documentation of itermonomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25198](https://github.com/sympy/sympy/issues/25198) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-06-01 |
| **Updated** | 2023-06-02 |

## Body

```py
help(itermonomials)
```

```text
    Case I. ``max_degrees`` and ``min_degrees`` are both integers
    =============================================================

    Given a set of variables $V$ and a min_degree $N$ and a max_degree $M$
    generate a set of monomials of degree less than or equal to $N$ and greater
    than or equal to $M$. The total number of monomials in commutative
    variables is huge and is given by the following formula if $M = 0$:
```

In particular this statement: `Given a set of variables $V$ and a min_degree $N$ and a max_degree $M$`. In context with what is written after, I think `$M$` and `$N$` are switched.

Now:

```text
    The total number of monomials in commutative
    variables is huge and is given by the following formula if $M = 0$:

        .. math::
            \frac{(\#V + N)!}{\#V! N!}

    For example if we would like to generate a dense polynomial of
    a total degree $N = 50$ and $M = 0$, which is the worst case, in 5
    variables, assuming that exponents and all of coefficients are 32-bit long
    and stored in an array we would need almost 80 GiB of memory! Fortunately
    most polynomials, that we will encounter, are sparse.
```

I would like to understand how `80 GiB of memory` was computed. `32-bit long` is 4 bytes. This is my calculations, which are way lower:

```py
nV, N = 5, 50
# number of monomials
nMon = int(factorial(nV + N) / (factorial(nV) * factorial(N)))
print(nMon)  # out: 3478761
# total number of integers to represent a fully dense polynomial.
# for each monomial, nV exponents + 1 coefficient
nInt = nMon * (nV + 1)
print(nInt)  # out: 20872566

# bytes per integer using int of C
bpi = 4
# total memory in MiB
print(nInt * bpi / 1024**2)  # out: 79.62252044677734

# bytes per integer using int of Python
bpi = 28
# total memory in MiB
print(nInt * bpi / 1024**2)  # out: 557.3576431274414
```

By running the following statement and looking at the system monitor:

```py
tmp = list(itermonomials([x, y, z, a, b], 50, 0))
```

You'll see your memory consumption goes up about 600MB... Hence the question, where does `80GiB` comes from?

Which leads me to another question. Given a symbolic expression, or a list of symbolic expressions, is it possible to reliably compute the memory used to store them?
