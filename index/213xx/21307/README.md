# 21307: Could not parse inequality chain in `parse_latex`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21307](https://github.com/sympy/sympy/issues/21307) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2021-04-13 |
| **Updated** | 2021-04-13 |

## Body

Hi,
I tried to use "`parse_latex`" to parse an inequality chain (`-1 \\leq x < 1`), but it raised an SympifyError(NotImplemented).

I think we should use recursion when dealing with chained expressions in `convert_relation`. Other parsing func may also have this problem, but I didn't verify them one by one. Do you think I have the right solution?

```Python
def convert_relation(rel):
    if rel.expr():
        return convert_expr(rel.expr())

    lh = convert_relation(rel.relation(0))
    rh = convert_relation(rel.relation(1))
    if rel.LT():
        return sympy.StrictLessThan(lh, rh)
    elif rel.LTE():
        return sympy.LessThan(lh, rh)
    elif rel.GT():
        return sympy.StrictGreaterThan(lh, rh)
    elif rel.GTE():
        return sympy.GreaterThan(lh, rh)
    elif rel.EQUAL():
        return sympy.Eq(lh, rh)
    elif rel.NEQ():
        return sympy.Ne(lh, rh)
```

ref: https://github.com/sympy/sympy/blob/master/sympy/parsing/latex/_parse_latex_antlr.py#L90
