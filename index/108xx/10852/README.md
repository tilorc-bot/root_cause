# 10852: Use conda for all Travis tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10852](https://github.com/sympy/sympy/issues/10852) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2016-03-17 |
| **Updated** | 2016-03-17 |

## Body

Now that we don't support Python 3.2, we should be able to use conda for all Travis tests, except probably the latex and sage tests. 

We can use conda-forge (https://conda-forge.github.io/) for any packages that are not in the Continuum repos. 

