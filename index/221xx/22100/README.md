# 22100: Kamke Test Suite

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22100](https://github.com/sympy/sympy/issues/22100) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2021-09-14 |
| **Updated** | 2021-09-20 |

## Body

I worked on making a [test suite](https://github.com/naveensaigit/kamke_test_suite/tree/gh-pages) with all ODEs from [Differentialgleichungen Lösungsmethoden und Lösungen](https://link.springer.com/book/10.1007/978-3-663-05925-7) by Kamke. There are however some issues that need to be resolved to make it fully functional and useful for SymPy.

1. In the `test_kamke.py`, I have implemented a context manager to facilitate timeout for `dsolve` or `checkodesol`. This timeout however doesn't work for some ODEs and due to this, the Github actions job runs indefinitely. @oscarbenjamin suggested using the `signal` module, but I couldn't get it to work locally.
2. A better structure should be figured out to represent system of ODEs (Chapters 8 and 9) in the test reports generated. It would be good to add the output of `classify_sysode`.

For more details, please refer to the [README](https://github.com/naveensaigit/kamke_test_suite/blob/gh-pages/README.md) of the repo which contains a demo of how to setup and run the test suite. 
