# 24156: euler no longer evaluates complex Floats correctly.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24156](https://github.com/sympy/sympy/issues/24156) |
| **State** | open |
| **Labels** | `combinatorics`, `functions` |
| **Opened** | 2022-10-22 |
| **Updated** | 2025-03-13 |

## Body

@Parcly-Taxel I bisected to this commit 6cdecdc1f454afb854c0b546034a012433dafba7

Before:
```
>>> z = Float(0.1) + Float(0.2)*I
>>> euler(13,z)
-3126.54721663773 + 565.736261497056*I
```

After:
```
>>> z = Float(0.1) + Float(0.2)*I
>>> euler(13,z)
-5461/2 - 1287*(0.1 + 0.2*I)**8/2 + 143*(0.1 + 0.2*I)**10/2 - 13*(0.1 + 0.2*I)**12/2 + (0.1 + 0.2*I)**13 + 7293*(0.1 + 0.2*I)**6/2 - 22165*(0.1 + 0.2*I)**4/2 + 26949*(0.1 + 0.2*I)**2/2
```

I haven't looked at the merge request yet, but the commit message doesn't explain why this change was made.
