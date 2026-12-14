# 7299: Slow tests on Travis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7299](https://github.com/sympy/sympy/issues/7299) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2014-03-18 |
| **Updated** | 2019-04-08 |

## Body

This issue lists all cases where Travis timed out.

TODO:
- [ ] Go through this list and comment out the slow tests, or refactor them
- [ ] Possibly move the slow tests into the section of Travis, which "can fail", without failing the whole test suite

https://travis-ci.org/sympy/sympy/jobs/20995436

```
sympy/simplify/tests/test_hyperexpand.py[43] .....fffff...wwwwwwwwwwwww.........
.
No output has been received in the last 10 minutes, this potentially indicates a stalled build or something wrong with the build itself.
```

