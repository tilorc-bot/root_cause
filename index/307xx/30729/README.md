# 30729: satisfiable returns incorrect SAT results when Z3 is unavailable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30729](https://github.com/sympy/sympy/issues/30729) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-11 |
| **Updated** | 2026-10-23 |

## Body

If Z3 isn't installed, `satisfiable(..., algorithm="z3")` silently falls back to DPLL2. That fallback treats arithmetic predicates as independent propositions, so a contradiction can appear satisfiable:

```python
from unittest.mock import patch
from sympy import Q, Symbol, satisfiable

x = Symbol("x", real=True)
expr = Q.gt(x, 0) & Q.lt(x, 0)

with patch("sympy.logic.inference.import_module", return_value=None):
    print(satisfiable(expr, algorithm="z3"))
```

Output:

```python
{Q.gt(x, 0): True, Q.lt(x, 0): True}
```

With Z3 installed, the result is `False`. Using DPLL2 with `use_lra_theory=True` also returns `False`.
I'd expect an `ImportError` when the requested solver isn't available, rather than silently losing arithmetic reasoning.
Tested on SymPy `1.15.0.dev` at `6cd6805754ae248c0aabaa64c1b6827ab7e54faf`. I mocked the dependency check to simulate Z3 not being installed.
Related to #30719.

