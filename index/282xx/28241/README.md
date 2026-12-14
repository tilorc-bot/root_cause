# 28241: both latex parsers change Addition order with 4 terms?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28241](https://github.com/sympy/sympy/issues/28241) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-07-14 |
| **Updated** | 2025-07-20 |

## Body

```python
import sympy
from sympy.parsing.latex import parse_latex

parse_latex("1+2+3") #gives (1 + 2) + 3 as expected.
parse_latex("1+2+3+4") #gives 4 + ((1 + 2) + 3), not expected. I expect ((1 + 2) + 3) + 4
```
Both parsing backends exhibit this behaviour.

Whereas
```python
sympy.sympify("1+2+3+4", evaluate = False) #gives 1 + 2 + 3 + 4
```
