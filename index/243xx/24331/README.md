# 24331: Limit of log(z) as z goes to 0 with z complex returns '-oo' instead of 'zoo'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24331](https://github.com/sympy/sympy/issues/24331) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2022-11-30 |
| **Updated** | 2022-12-13 |

## Body

```
import sympy as s
z = s.Symbol('z', complex=True)

str(s.limit(s.log(z), z, 0))
```
Output is `'-oo'`, it should be `-zoo`. It seems like the assumption is not handled (properly).

```
import sympy as s
z = s.Symbol('z', infinite=True)

str(s.limit(s.log(z), z, 0))
```
returns `'zoo'`.
