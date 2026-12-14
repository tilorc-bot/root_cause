# 21040: Unevaluated `Mod` node contains large integers cannot be evaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21040](https://github.com/sympy/sympy/issues/21040) |
| **State** | open |
| **Labels** | `core.evalf`, `functions` |
| **Opened** | 2021-03-05 |
| **Updated** | 2021-03-11 |

## Body

```python
import sympy
import sys
from sympy import N, sqrt, Mod
print()
print(sys.version)
print(sympy.__version__)


e=(
	7734043559142197183103118037623786938037237389312951610593388932346002789141178639329662491882895667097082265600000000000
	-
	2923193698061588667580827727825975899020305383427191489666859467906833970547985241432587015720283460060137270771214832317*sqrt(7)
	) % sqrt(7)
assert e.func==Mod
assert N(e, 1000).func==Mod
assert N(e, 1000, maxn=5000).func==Mod
```

All the assertions passes (`N` doesn't work).
