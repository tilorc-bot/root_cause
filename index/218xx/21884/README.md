# 21884: Adopt NEP 29 - Python support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21884](https://github.com/sympy/sympy/issues/21884) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2021-08-16 |
| **Updated** | 2023-05-23 |

## Body

Should SymPY adopt NEP 29?
https://numpy.org/neps/nep-0029-deprecation_policy.html

It prescribes a policy for how long to support different Python versions (and numpy versions) for the scientific Python ecosystem. The relevant part for SymPy is just how long to support a given version of Python.

Adopting NEP 29 would mean dropping support for Python 3.6 in the next SymPy release (it could be removed from CI right now).

The main advantage in adopting NEP 29 as I see it is just that it means there is a clearly written support policy. If that policy is problematic then there can be a broader discussion than just SymPy but otherwise I think it makes sense for SymPy to synchronise with related projects.


