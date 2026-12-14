# 18330: Remove automatic capitalization for numpydoc builder for custom sections

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18330](https://github.com/sympy/sympy/issues/18330) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2020-01-14 |
| **Updated** | 2021-08-17 |

## Body

Regarding the comment https://github.com/sympy/sympy/pull/18317#discussion_r366121656

I've found out the reason why `Compressed LU storage` is always becoming `Compressed Lu Storage`

And this seems like unnecessarily restricting the freedom.
https://github.com/sympy/sympy/blob/b288152a85fc1b3c50a05272f36de2e95395a618/doc/ext/docscrape.py#L319-L321

I don't think that it had been issue in the `numpydoc` upstream.
I may post this as an issue in the numpydoc.
But if we are just going to hard fork the doc builder, the change can be made here as well.
