# 30420: Basic._constructor_postprocessor_mapping registrations are silently ignored due to stale @cacheit cache

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30420](https://github.com/sympy/sympy/issues/30420) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-05 |
| **Updated** | 2026-09-05 |

## Body

### Summary

`Basic._constructor_postprocessor_mapping` (a documented, public extension point — `sympy.vector`, `sympy.tensor`, `sympy.matrices.expressions.matexpr`, and `sympy.physics.quantum.transforms` all write into it) is read by two `@cacheit`-memoized helpers in `sympy/core/basic.py`:

```python
@cacheit
def _get_postprocessors(clsname, arg_type):
    ...
@cacheit
def _get_postprocessors_for_type(arg_type):
    return tuple(
        Basic._constructor_postprocessor_mapping[cls]
        for cls in arg_type.mro()
        if cls in Basic._constructor_postprocessor_mapping
    )
```

These are keyed only on class/type, but their actual output depends on the CURRENT contents of the mutable `Basic._constructor_postprocessor_mapping` dict. Mutating that dict never calls `sympy.core.cache.clear_cache()`.

Contrast with the safe pattern one file over: `sympy/core/parameters.py`'s `_global_parameters.__setattr__` explicitly calls `clear_cache()` on every value change, specifically to prevent this exact class of staleness. `Basic._constructor_postprocessor_mapping` has no equivalent guard.

### Effect

Registering (or re-registering — e.g. hot-reloading a plugin in a notebook) a postprocessor for a class **after** any `Add`/`Mul`/`Pow` construction involving that class has already run is silently ignored, until something else happens to call `clear_cache()` for an unrelated reason.

Existing tests never catch this because they register postprocessors at *module* level, before any instance of the target class is ever constructed. SymPy's own built-in usages (vector/tensor/matexpr/quantum) are safe in practice for the same reason — the registration line lives in the module that defines the class, so it always runs at first import. The bug only surfaces for *runtime* registration, a pattern the API's plain dict-assignment design doesn't forbid or document against.

### Code to Reproduce

```python
import sympy
from sympy import Symbol
from sympy.core.basic import Basic

class Marker(Symbol):
    pass

a = Marker("a")
b = Marker("b")

before = 3 * a
print(before)              # 3*a  (no postprocessor registered yet)

Basic._constructor_postprocessor_mapping[Marker] = {
    "Mul": [lambda expr: sympy.Integer(999)],
}

after = 3 * b               # a different, never-before-multiplied instance
print(after)                 # expected: 999   actual: 3*b  -- postprocessor silently skipped
```

Output:
```
3*a
3*b
```

Calling `sympy.core.cache.clear_cache()` before the third multiplication makes it correctly return `999`, confirming the stale-cache mechanism is the root cause (not e.g. mro resolution or postprocessor dispatch logic itself).

### Solution you'd like

Either:
(a) call `sympy.core.cache.clear_cache()` wherever `_constructor_postprocessor_mapping` is mutated (mirroring `parameters.py`'s pattern), or
(b) make the mapping version-stamped/observable so the two `@cacheit` lookups can invalidate precisely, or
(c) at minimum, document that postprocessors must be registered before any instance of the target class is used in a `Basic` expression.

### Additional context

Reproduces on `sympy` `main` @ `cd440130a25ec0d1aa6463a6606766f3004a1a4b` (2026-09-04) and on PyPI `sympy==1.14.0`, Python 3.12.10, Windows. Note `_exec_constructor_postprocessors` is marked `# WARNING: This API is experimental.`, which softens priority but this wasn't found documented as a known/accepted limitation the way e.g. the `evaluate(False)` multithreading caveat in `parameters.py` is.

Searched issues/PRs for `postprocessor`, `_get_postprocessors`, `_constructor_postprocessor_mapping`, `cacheit stale` — no matching prior report found.

Found via a systematic property-based audit (cache/invalidation consistency across `@cacheit` usages) run across several widely-used Python libraries; the repro above was written and independently run before filing, with matching output both times.

