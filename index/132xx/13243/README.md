# 13243: Improvements to Rubi

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13243](https://github.com/sympy/sympy/issues/13243) |
| **State** | open |
| **Labels** | `integrals.rubi` |
| **Opened** | 2017-09-02 |
| **Updated** | 2018-04-09 |

## Body

Here are some of the issues with the current Rubi integrator in master:

* [x] Rubi module is not tested in master (#13242)
* [x] Rubi tests hang in master (#13239)
* [x] Syntax errors (#13244, #13245)
* [x] Maximum recursion error (#13247)
* [ ] `rubi_integrate` is 7.6x slower than `integrate` (#13240)
* [ ] `rubi_integrate` takes over 2 min to import (#13241)

These might not turn out to be bugs, but we should check it:

* [x] verify `rubi_integrate(1/(a + b*x**2), x)` #13246
