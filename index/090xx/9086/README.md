# 9086: With mod_wsgi pretty printing tries to access sys.stdout which is restricted

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9086](https://github.com/sympy/sympy/issues/9086) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2015-03-03 |
| **Updated** | 2019-03-22 |

## Body

When using sympy with mod_wsgi pretty printing (with unicode) tries to determine encoding of sys.stdout. When running under mod_wsgi sys.stdout is restricted from all access and thus causing a traceback.

Function in question is `pretty_try_use_unicode()?`

