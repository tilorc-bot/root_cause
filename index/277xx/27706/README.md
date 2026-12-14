# 27706: Follow-up to convert_to() issue #26423

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27706](https://github.com/sympy/sympy/issues/27706) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-06 |
| **Updated** | 2025-03-06 |

## Body

(1) Issue #26423 originally reported the code

`from sympy.physics.units import *`
`from sympy import *`
`convert_to(sqrt(meter ** 2 + meter ** 2.0), [meter])`

to give `sqrt(m ** 2 + m ** 2.0) * m` instead of `m` which evaluates correctly (although not simplified) to `sqrt(m ** 2 + m ** 2.0)` with sympy 1.13.3.

However, multiplying the previous expression by meter, that is

`convert_to(sqrt(meter ** 2 + meter ** 2.0) * meter, [meter])`

evaluates wrongly to `sqrt(m ** 2 + m ** 2.0) * m ** 2` very similar to the original issue.

(2) While the inability to simplify the expression `m **2 + m ** 2.0` is not a mistake by itself, it makes tests for equality unsafe:

`simplify((meter ** 2 + meter ** 2.0) / meter ** 2) == 2`

correctly evaluates to `True` but

`simplify(meter ** 2 + meter ** 2.0) == 2 * meter ** 2`

evaluates to `False`.
