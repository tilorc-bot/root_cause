# 30156: Add the ability to benchmark our SAT/SMT solver against professional solvers by handling arbitrary SMTLIB files

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30156](https://github.com/sympy/sympy/issues/30156) |
| **State** | open |
| **Labels** | `GSoC`, `logic` |
| **Opened** | 2026-07-27 |
| **Updated** | 2026-07-27 |

## Body

There exist standard benchmarks for SMT solvers but we can not actually test sympy's SMT capabilities against them. We should add the ability to use these benchmarks so that we can ensure the correctness of our implementations and so we can better measure what effects on performance new features add.  

Currently the ability to test DIMACS files exists:

- https://github.com/sympy/sympy/blob/master/sympy/logic/tests/test_dimacs.py
- https://github.com/sympy/sympy/blob/master/sympy/logic/utilities/dimacs.py

We should implement a similar capability for SMTLIB. However, rather than adding tests to our test suite that use SMTLIB like what has been done for DIMACS, it should be enough to add a command-line utility for developers that can take a list of `.smt` files and run our algorithms on them (or raise informative error messages as to why they can't be handled). 

Some features I think this tool should have:
- The option to have the solver timeout if it's not able to solve a file in a particular time with a reasonable default time. 
- Informative error messages for when the parser can't handle things or the problem requires functionality that is not implemented. 
- The option to run the tests on our algorithms or through any of the wrappers that have been implemented such as [z3_wrapper.py](https://github.com/sympy/sympy/blob/master/sympy/logic/algorithms/z3_wrapper.py).
- Statistics about how long it took to run files. Could be good to break this down by how long different steps took such as parsing, creating/initializing the problem, and solving it. 
