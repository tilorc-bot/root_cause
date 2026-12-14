# 25597: `TextBackend` gives error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25597](https://github.com/sympy/sympy/issues/25597) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2023-08-26 |
| **Updated** | 2023-10-04 |

## Body

```python
from sympy import *

x = Symbol('x')
plot(sin(x), (x, 0, 1), backend="text")
```
Gives the error 

`TypeError: float() argument must be a string or a real number, not 'complex'`

Although there were tests with `textplot`, I don't think that that catches the issue because they were all unit tests and there was no E2E test from `plot`.

the line plot had started to use complex numbers as ranges
and it had come from

https://github.com/sympy/sympy/blob/a0673de13b81e06b0fcdba9ea938cbbd098f9ea7/sympy/plotting/series.py#L1298
