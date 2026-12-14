# 23442: Make parse_expr configurable to parse x_1y as x_1*y

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23442](https://github.com/sympy/sympy/issues/23442) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2022-04-29 |
| **Updated** | 2022-04-29 |

## Body

In SymPy Beta if I type x_1y I get an [awful result](https://sympy-beta.vercel.app/input/x_1y) : `x*Symbol('_')*Number('1')*y`.
While Wolfram|Alpha parse it [intuitively](https://www.wolframalpha.com/input/?i=x_1y) as `x_1*y`.
I parse the input by `parse_expr` with some customized transformations, including `split_symbols_custom` and `implicit_multiplication`.
The `split_symbols_custom` takes a predict function to decide whether a symbol name (`x_1y` here) should be split. In this case, it should be split, and my predict function does return `True`. Then the `_split_symbols` function does split, but in a char-by-char manner to get x,_,1,y.
https://github.com/sympy/sympy/blob/03221549af612a22be484d25c3aab82264af3c6d/sympy/parsing/sympy_parser.py#L406-L413
I want to change that behavior in a way that is least harmful: allow `predict` to return `int`.
If it returns `bool`, follow previous behavior. If it returns `int`, the return value indicates the index to split, here it should be 2, so we get `x_1` and remaining `y`, then call predict again with `y`, we should get 1. As a result we are done with `x_1` and `y`.
I'll make a PR if it makes sense.
