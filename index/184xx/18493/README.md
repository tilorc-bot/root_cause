# 18493: Refactoring the diophantine module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18493](https://github.com/sympy/sympy/issues/18493) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2020-01-27 |
| **Updated** | 2022-06-03 |

## Body

Intending to refactor the various diophantine solvers to put them under a common interface (i.e., one class that handles parameters, permutations, equation properties, solutions etc).

Task list:

- [x] Create a package for all diophantine related files #18415
- [ ] Create a util file for common functionality #18485
- [ ] Create new solution and diophantine classes that can be used to represent any Diophantine equation and solution set, as well as internally handling parameters
- [ ] Split individual solvers into their own files, and use classes for each solver
- [ ] (Possible) Move some of the helper functions such as `prime_as_sum_of_two_squares` into the number theory module
