# 21217: Improve doctest skipping in rst files

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21217](https://github.com/sympy/sympy/issues/21217) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2021-03-31 |
| **Updated** | 2021-03-31 |

## Body

Right now if a doctest needs to be conditionally skipped (because some dependency isn't installed) in an rst file, it is done by adding it to a blacklist in sympy/testing/runtests.py.

We should instead use a Sphinx directive to do this. For instance, https://www.sphinx-doc.org/en/master/usage/extensions/doctest.html#skipping-tests-conditionally, or, if that cannot be applied directly, we can make our own Sphinx directive to do it.

Another issue is that blacklisted rst files aren't shown as skipped when the doctest runner runs. They just aren't printed at all. This is misleading. Blacklisted files should still be shown as skipped, with a reason, so that we can be aware of which doctests aren't actually being run. 
