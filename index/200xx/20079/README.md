# 20079: Zipf's law/ Zipf distribution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20079](https://github.com/sympy/sympy/issues/20079) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-09-13 |
| **Updated** | 2021-02-16 |

## Body

Zipf's law is an empirical law formulated using mathematical statistics that refers to the fact that many types of data studied in the physical and social sciences can be approximated with a Zipfian distribution, one of a family of related discrete power-law probability distributions. **Zipf distribution is related to the zeta distribution but is not identical.**

read more about this over here:-
https://en.wikipedia.org/wiki/Zipf%27s_law

Now the Zipf law also uses harmonic number to compute its `PDF, MGF, and CF` so it's really necessary to add functionality for harmonic number if it is not already available in sympy something like this can be used:-
```
# harmonic number required to compute pdf for zipf's distribution/ zip law
def harmonic_number(n, m):
    number = S.Zero
    if n >= S.One and m >= S.Zero:
        number = harmonic_number(n-1, m) + (1/ n**m)
    return number
```

moving on further its pdf can also be computed like:-
```
def pdf(k, s, N):
    if s >= S.Zero and N >= S.One:
        return (1/ k**s) / (harmonic_number(N, s))
```

all of this then further be compiled in a separate class for `zipf distribution` along with its related functionalities.
and also I guess its good to add under sympy specifically in `drv_types` as it is identical to zeta distribution.
