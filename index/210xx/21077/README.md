# 21077: SymPy can't compute residue of exp(-1/z**2) * cos(1/z) for essential singularity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21077](https://github.com/sympy/sympy/issues/21077) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-03-13 |
| **Updated** | 2021-03-13 |

## Body

```python3
from sympy import *

z = Symbol('z')
residue(exp(-1/z**2) * cos(1/z), z, 0)
```
Gives `PoleError: Cannot expand cos(1/z) around 0`

There may not be a reliable way to compute residues at essential singularity, but I suggest if this can use some heuristics like evenness property, if we can't compute Laurent series.

Other examples which may need heuristics:
`residue(z**2 * sin(1/z), z, 0)`
`residue(exp(1/z) / (z**2 + 1), z, 0)`
