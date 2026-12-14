# 29778: sympy.stats: mixed bare/concrete probability spaces crash in pspace() / IndependentProductPSpace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29778](https://github.com/sympy/sympy/issues/29778) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2026-05-18 |
| **Updated** | 2026-05-31 |

## Body

Reproduced on master (`sympy 1.15.0.dev`); traceback matches the issue.

The failure appears to originate in `pspace(expr)` (`sympy/stats/rv.py`).

When an expression mixes a bare `RandomSymbol` (`pspace == PSpace()`) with a concrete RV, `pspace()` falls through to `IndependentProductPSpace(...)`, which eventually iterates `space.values` and crashes in `PSpace.domain` at:

```python
return self.args[0]
```

because the bare `PSpace()` has no args.

I can also reproduce the same root cause with:

```python
P(A + B > 0)
E(A * B)
```

while:

```python
E(A + B)
```

succeeds because expectation linearizes the sum before calling `pspace()`.

I'm planning to investigate a fix. Would you expect the preferred locus to be:

* `pspace()` handling of mixed spaces, or
* the empty-`PSpace()` contract itself?

