# 13447: meijerg intergration has a signficant slowdown after 1.0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13447](https://github.com/sympy/sympy/issues/13447) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-10-14 |
| **Updated** | 2017-10-14 |

## Body

It is difficult to identify due to the commits not giving consistent readings wrt to adjacent commits, but a 150x slowdown seems present:

http://www.moorepants.info/misc/sympy-asv/#integrate.TimeIntegration01.time_doit_meijerg
