# 26677: BUG: inconsistent results while parsing unpaired bracket

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26677](https://github.com/sympy/sympy/issues/26677) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-06-06 |
| **Updated** | 2024-06-30 |

## Body

```python
from sympy.parsing.latex import parse_latex

# test case 1
print(parse_latex(r"x [ x + 1"))
print(parse_latex(r"x ( x + 1"))

# test case 2
print(parse_latex(r"[ x + 1"))
```
output 1:
```
x
x
```

output 2:
```
sympy.parsing.latex.errors.LaTeXParsingError: missing ']' at '<EOF>'
[ x + 1
~~~~~~~^
```
