# 28404: parse_latex_lark gets ambiguity when parsing "\sin{x} + 5"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28404](https://github.com/sympy/sympy/issues/28404) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2025-09-16 |
| **Updated** | 2025-10-25 |

## Body

When I tried to parse `\sin{x} + 5`, the `parse_latex_lark()` returned like:
```
>>> parse_latex_lark("\sin{x} + 5")
Tree('_ambig', [sin(x + 5), sin(x) + 5])
```
But for math operator commands like `\sin` and `\exp`, the variables inside can be limited well by braces and parentheses.

I checked the lark file `grammar.lark`, functions above are written as:
```
338    exponential: FUNC_EXP _expression
356    sin: FUNC_SIN _expression
```
however, `\sqrt` is written as:
```
346    square_root: FUNC_SQRT group_curly_parentheses
347        | FUNC_SQRT group_square_brackets group_curly_parentheses
```

So maybe, (I don't know Lark at all,) `\sin` can be written as:
```
sin: FUNC_SIN (group_curly_parenthese | group_round_parenthese)
```
to deal with such problems?
