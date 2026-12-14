# 30063: AutoLev parser uses truncated 0.0174533 instead of pi/180 for degrees-to-radians conversion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30063](https://github.com/sympy/sympy/issues/30063) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-13 |
| **Updated** | 2026-07-13 |

## Body

The AutoLev-to-SymPy translator hardcodes a truncated value of the degrees-to-radians conversion factor.

**Location:** `sympy/parsing/autolev/_listener_autolev_antlr.py`, line 1167

```python
factor = 0.0174533
```

`0.0174533` is `pi/180` rounded to 6 significant figures. The exact value is `pi/180 = 0.017453292519943295` (15-16 significant figures in a double). Using the truncated literal introduces a relative error of about 4x10^-7 into every angle the translator converts from degrees to radians.

Because this lives in the AutoLev parser, the error is applied silently during translation and ends up baked into otherwise-symbolic output, where a user would reasonably expect an exact `pi/180`.

**Suggested fix**

```python
factor = pi/180
```

`pi` is already available in this module, so the conversion becomes exact with no other change.

