# 14315: The validity of the relation expr == expr.func(*expr.args)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14315](https://github.com/sympy/sympy/issues/14315) |
| **State** | open |
| **Labels** | `Documentation`, `matrices` |
| **Opened** | 2018-02-23 |
| **Updated** | 2019-02-26 |

## Body

[SymPy Tutorial](http://docs.sympy.org/latest/tutorial/manipulation.html#recursing-through-an-expression-tree) says in part: 

> Every object in SymPy has two very important attributes, func, and args.

> Every well-formed SymPy expression must either have empty args or satisfy `expr == expr.func(*expr.args)`. 

Neither is true when `expr = Matrix([[1, 2], [3, 4]])`, as Matrix has neither func nor args attributes. Matrix does not inherit from Basic. There may be other exceptions too. I see two ways to go about this.

1. Amend the tutorial to say there are exceptions to the stated rules (and maybe list the exceptions?)
2. Implement func and args for SymPy objects that do not inherit from Basic (what are these objects?). 
