# 6300: Inconsistencies about RandomDomain

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6300](https://github.com/sympy/sympy/issues/6300) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2012-03-29 |
| **Updated** | 2020-07-29 |

## Body

```
I've recently realised that the biggest issue preventing me from making sense of the structure of sympy.stats is that RandomDomain subclasses are very inconsistent. Some have an integrate() method, but others don't. RandomDomain is described as having the structure RandomDomain(symbols, set), but some subclasses replace the set with an ad-hoc "elements" thingy. And though PSpace.where() looks like the obvious way to create a "conditional domain" from a PSpace, this method isn't always used.

I've started a branch "stats6" to tackle these problems.
```

Original issue for #6300: http://code.google.com/p/sympy/issues/detail?id=3201
Original author: https://code.google.com/u/101272611947379421629/

