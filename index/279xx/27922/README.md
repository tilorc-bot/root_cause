# 27922: parse_latex method without evaluating will cause an error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27922](https://github.com/sympy/sympy/issues/27922) |
| **State** | open |
| **Labels** | `evaluate`, `parsing`, `parsing.latex`, `unevaluated` |
| **Opened** | 2025-04-09 |
| **Updated** | 2025-04-09 |

## Body

The code to reproduce the error is as follows:

```python3

from sympy import evaluate
from sympy.parsing.latex import parse_latex

with evaluate(False):
    r = parse_latex(r"a = 42 + 1")
```

```
Traceback (most recent call last):
  File "/sympy/my/test.py", line 7, in <module>
    r = parse_latex(r"a = 42 + 1")
        ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/sympy/sympy/parsing/latex/__init__.py", line 194, in parse_latex
    _latex = import_module(
             ^^^^^^^^^^^^^^
  File "/sympy/sympy/external/importtools.py", line 145, in import_module
    mod = __import__(module, **import_kwargs)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/sympy/sympy/parsing/latex/_parse_latex_antlr.py", line 8, in <module>
    from sympy.physics.quantum.state import Bra, Ket
  File "/sympy/sympy/physics/__init__.py", line 5, in <module>
    from . import units
  File "/sympy/sympy/physics/units/__init__.py", line 215, in <module>
    from .systems import (
  File "/sympy/sympy/physics/units/systems/__init__.py", line 4, in <module>
    from sympy.physics.units.systems.si import SI
  File "/sympy/sympy/physics/units/systems/si.py", line 130, in <module>
    SI.set_quantity_dimension(lux, luminous_intensity / length ** 2)
  File "/sympy/sympy/physics/units/dimensions.py", line 53, in set_quantity_dimension
    raise ValueError("expected dimension or 1")
ValueError: expected dimension or 1
```

This is caused by the delayed import：
https://github.com/sympy/sympy/blob/495e45d0681b6c5f39283504a3752a1a7616bca6/sympy/parsing/latex/__init__.py#L194-L196

The expressions in `sympy/physics/units/systems/si.py` will be constructed in the context where evaluate is set to False.

