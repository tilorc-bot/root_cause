# 25253: ecm.py should use sympy-seeded random number generator; primefactors should accept `factorint` keywords

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25253](https://github.com/sympy/sympy/issues/25253) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-06-17 |
| **Updated** | 2023-12-18 |

## Body

Greetings.

Integer factorization using code such as this:

```
from sympy import primefactors
from timeit import default_timer as timer
start = timer()
print (primefactors(1111111111111111111111111111111111111111111111111111111111111111111111111111111111))
end = timer()
print(end - start)
```

takes very different runtimes for each call. One user reports runtimes of:

```
157.78903823095607

98.25994733098196

103.65130478399806

110.66390570497606

309.7015662890044
```

seconds, all on the same computer and another user reports:

```
143.1462114790338

293.5698876410024

523.6875524830539

244.05478483595653

41.27652587596094

425.0380747059826
```
seconds on a different computer.

(Originally discussed and localized here: https://octave.discourse.group/t/symbolic-pkg-has-a-strange-delay/4611/11)

It would be nice if SymPy could return the same runtime for the same input.
