# 26108: parse_mathematica does not handle inequality

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26108](https://github.com/sympy/sympy/issues/26108) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-01-23 |
| **Updated** | 2024-03-02 |

## Body

`parse_mathematica` does not seem to handle inequalities.

```
from sympy.parsing import mathematica
a = "Inequality[1, Less, x, Less, 5]"
b = mathematica.parse_mathematica(a)
```

The output should be equivalent to:
```
x = sym.Symbol("x")
c = (x>1) & (x<5)
```

Am I doing something wrong, or the parser does not support inequalities? 
