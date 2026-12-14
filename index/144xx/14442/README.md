# 14442: Should AlgebraicField be a Composite domain?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14442](https://github.com/sympy/sympy/issues/14442) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-09 |
| **Updated** | 2019-02-26 |

## Body

This issue triggered by [that TODO](https://github.com/sympy/sympy/blob/4edfd3c7342dce7ebc672f36cde11314b21d8724/sympy/polys/rings.py#L441).  There is no a clear notion for "composite domain" (as usually), but it seems to mean "something that has both ``symbols`` and ``domain`` attributes".  Which is valid for current ``CompositeDomain``'s and ``AlgebraicField``.  In addition, CompositeDomain currently must support ``order``, which might be a bad idea, [see this](https://github.com/sympy/sympy/issues/14220#issuecomment-371444774) and has slightly different argument convention in the constructor (``__init__(self, dom, symbols)`` vs ``__init__(self, dom, *ext)``).

