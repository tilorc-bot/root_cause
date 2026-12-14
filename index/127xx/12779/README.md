# 12779: Risch algorithm could split out more nonelementary cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12779](https://github.com/sympy/sympy/issues/12779) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2017-06-21 |
| **Updated** | 2017-09-09 |

## Body

From discussion on jksuom/sympy gitter channel (starting [here](https://gitter.im/jksuom/sympy?at=5947568d22d02adf2881a73a)).

Currently in Risch, if `integrate_hyperexponential` or `integrate_primitive` fails, the whole polynomial part is returned as nonelementary. But actually, it should try to recursively compute the constant term. This would let it split out integrals like `risch_integrate(x + exp(x**2))`, which currently just gives `NonElementaryIntegral(x + exp(x**2), x)`. 

Most of the logic is correct already, we just need to change how the `i` term that is returned from those functions works (and remember that breaking internal API for Risch functions is just fine). 

CC @gxyd @jksuom 
