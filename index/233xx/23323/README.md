# 23323: Expression of type "Expr | int" cannot be assigned to declared type "Expr"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23323](https://github.com/sympy/sympy/issues/23323) |
| **State** | open |
| **Labels** | `mypy`, `pyright` |
| **Opened** | 2022-04-05 |
| **Updated** | 2022-10-24 |

## Body

I known this is not a problem but for type safe writting, is there a way to craft an Expr that handles the input types and make mypy no mistake?
![image](https://user-images.githubusercontent.com/50224521/161799358-c7edc182-1aaf-46e4-85af-c864c18321d3.png)

