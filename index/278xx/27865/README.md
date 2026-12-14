# 27865: Inconsistent Assumptions Handling in ```ask``` when dealing with inequalities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27865](https://github.com/sympy/sympy/issues/27865) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-04-01 |
| **Updated** | 2025-04-09 |

## Body

**Description:**
The ask() function in SymPy should raise an ```InconsistentAssumptions``` error when contradictory assumptions are provided. However, in the following cases, it returns ```True```, which is incorrect:

```
from sympy import symbols, Q, ask

x = symbols("x")

print(ask(Q.real(x), Q.positive(x) & Q.lt(x, -2)))  # Expected: InconsistentAssumptions error, Got: True
print(ask(Q.real(x), Q.negative(x) & Q.gt(x, 2)))  # Expected: InconsistentAssumptions error, Got: True
```
**Expected Behavior:**
The function should detect contradictory conditions and raise an ```InconsistentAssumptions``` error instead of returning True.
