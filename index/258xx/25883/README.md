# 25883: Solving equations like Eq(Mod(192*i0, 2304), 0)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25883](https://github.com/sympy/sympy/issues/25883) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2023-11-07 |
| **Updated** | 2024-01-01 |

## Body

I'd like to be able to solve equations like

```py
Eq(Mod(192*i0, 2304), 0)
```

where `i0` is defined with `integer=True`. solve() currently cannot handle this equation. solveset can:

```py
>>> solveset(Eq(Mod(192*i0, 2304), 0), i0, Integers)
ImageSet(Lambda(_n, 12*_n), Integers)
```

But the problem is that the output of solveset isn't useful as is. 

Ideally, I'd like to get `Eq(Mod(i0, 12), 0)`. 

What would be the best way to implement this? Some alternatives I can think of are:

- Implement support in solve(). The solution `Eq(Mod(i0, 12), 0)` is a bit odd for solve though. I'm not sure how it would fit in the API.
- Add some sort of function to translate the set `{12⋅n │ n ∊ ℤ}` to a boolean.
- A new function for solving/simplifying modular equations.

I think the algorithms aren't the hard part here. For now I just want to be able to solve basic linear modular equations. I'm just unclear for now where this should go. 
