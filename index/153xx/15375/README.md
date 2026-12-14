# 15375: Switch from our forked numpydoc sphinx extension to the napoleon extension included with sphinx

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15375](https://github.com/sympy/sympy/issues/15375) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2018-10-10 |
| **Updated** | 2023-01-24 |

## Body

We forked numpydoc as some point and have made modifications, for example we added support for custom section headers. If our changes to numpydoc can be upstreamed to napoleon, we could drop our fork and switch to the maintained official extension. See discussion at https://github.com/sympy/sympy/issues/15370#issuecomment-428731466 for some more information.
