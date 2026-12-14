# 12235: Introduce a constants module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12235](https://github.com/sympy/sympy/issues/12235) |
| **State** | open |
| **Labels** | `physics`, `physics.units` |
| **Opened** | 2017-03-01 |
| **Updated** | 2020-12-24 |

## Body

Currently `sympy.physics.units` does not only contain units but also constants.
This is in my oppinion confusing, and furthermore we could have clashes with (or at least
risk of people mixing up) prefixes and constant symbols - c & k comes to mind (speed of light/centi & Boltzmann's constant/kilo).

I propose that we introduce a new module `sympy.physics.constants` with physcial constants from CODATA (we might even want to version them with CODATA releases to support truly reproducible work - but that might be going a bit too far).

We could look at https://github.com/python-quantities/python-quantities/tree/master/quantities/constants
as a starting point. 
