# 23228: EPath improvement for setting value of sub-expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23228](https://github.com/sympy/sympy/issues/23228) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-03-12 |
| **Updated** | 2022-04-03 |

## Body

Hello,
I find it a bit weird how to change a sub-expression inside an expression. The first line below is impossible. The second line works, but is not very intuitive and is unnecessarily complicated.
```
EXPR.args[0].args[1] = NEW_SUB_EXPRESSION   # Impossible
epath("/[1]/[0]", EXPR, lambda subexpr: NEW_SUB_EXPRESSION)   # Works
```
Could the situation be improved in such a way that the two lines below would work?
```
EPath("/[1]/[0]").set(EXPR, NEW_SUB_EXPRESSION)
epath("/[1]/[0]", EXPR, repl=NEW_SUB_EXPRESSION)
```
This would imply creating a set() method in EPath, which would simply call apply() in the background. If you are not affraid, I could write the change and send a pull request.
