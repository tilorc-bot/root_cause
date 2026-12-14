# 19049: Use Unicode superscript numeric characters for exponents?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19049](https://github.com/sympy/sympy/issues/19049) |
| **State** | open |
| **Labels** | `printing`, `printing.pretty` |
| **Opened** | 2020-04-01 |
| **Updated** | 2025-12-08 |

## Body

We might consider whether to use [Unicode superscript numeric characters](https://en.wikipedia.org/wiki/Unicode_subscripts_and_superscripts) like ² for Unicode pretty printing. 

They don't generalize to general expressions, and they would look bad when mixed with other superscripts, but I think if an expression contains only numeric exponents, which is pretty common, we should consider using them. Maybe it could even apply to subexpressions, like if a whole Add is a polynomial we can use it. We also have to restrict the base to being something that is only one vertical line tall. 

Consider

```
   3    2
3⋅x  - x  + 3⋅x
````

vs.

```
3⋅x³ - x² + 3⋅x
```

The second one is easier to read, because you don't have to think about how the exponents align with the monospace characters. Though others may disagree, so if you think it actually looks worse, let me know.

The main concern here is if these characters are widely supported by fonts. If anyone sees block for one of the following characters, let me know (also try pasting them in your terminal). The first character is a minus sign

````
⁻⁰¹²³⁴⁵⁶⁷⁸⁹
```
