# 13704: Add option to project model onto selected subset of variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13704](https://github.com/sympy/sympy/issues/13704) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2017-12-08 |
| **Updated** | 2019-02-27 |

## Body

It would be useful in `sympy.logic.inference.satisfiable` to have an option such as `project_onto` which would be a set of variables, a subset of free variables of the SAT instance formula. When a model is found, only distinct assignments to variables from this subset are returned. This would be especially useful combined with `all_models=True` when the SAT instance has some auxiliary variables, so that equivalent models are not returned.
