# 19352: [GSoC] Tracking tasks for adding control package

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19352](https://github.com/sympy/sympy/issues/19352) |
| **State** | open |
| **Labels** | `GSoC`, `physics.control` |
| **Opened** | 2020-05-18 |
| **Updated** | 2024-07-11 |

## Body

These are the following tasks that need to be completed in order to add a control package to SymPy: 

- [ ]  Adding `StateSpace` class, with basic functionality and unit tests (+ documentation).

- [x] Adding `TransferFunction`, `Series`, `Parallel`, and `Feedback` classes, with basic functionality and unit tests (+ documentation). 

- [ ] Adding `TransferFunctionMatrix` class, with basic functionality and unit tests (+documentation).

- [ ] Adding `root_locus` & `bode` plots along with documentation.

Here's the list of functionality that should be implemented: 
https://github.com/sympy/sympy/pull/19390#discussion_r429689296

Base PRs:
1. https://github.com/sympy/sympy/pull/18436
2. https://github.com/sympy/sympy/pull/17866



Open PRs:
* Add `TransferFunctionMatrix` class in physics.control #19761
 
 
Merged PRs:
* Add `TransferFunction`, `Series`, `Parallel`, and `Feedback` classes for control package. #19390 
* Add other useful methods in `TransferFunction` class #19896
