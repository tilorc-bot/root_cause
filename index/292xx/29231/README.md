# 29231: mpmath 1.4.0 cannot be used

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29231](https://github.com/sympy/sympy/issues/29231) |
| **State** | open |
| **Labels** | `mpmath` |
| **Opened** | 2026-02-24 |
| **Updated** | 2026-11-15 |

## Body

mpmath 1.4.0 was just released. Because of a cap in sympy I couldn't test it

```
    The user requested mpmath==1.4.0
    sympy 1.14.0 depends on mpmath<1.4 and >=1.1.0
```

I assume there was a good reason for capping, but in general I find that capping dependencies creates more problems than it solves. I couldn't explain this better than this blog post: https://iscinumpy.dev/post/bound-version-constraints/
