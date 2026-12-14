# 14385: Should 0 times UnevaluatedExpr return 0?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14385](https://github.com/sympy/sympy/issues/14385) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-03-04 |
| **Updated** | 2019-02-26 |

## Body

[Documentation of UnevaluatedExpr says](http://docs.sympy.org/latest/tutorial/manipulation.html#prevent-expression-evaluation): 

> By unevaluated it is meant that the value inside of it will not interact with the expressions outside of it to give simplified outputs. 

However, this looks like an interaction giving a simplified output: 
```
>>> var('x')
>>> 0 * UnevaluatedExpr(x)
0
``` 
I encountered this because I thought that wrapping a unit in UnevaluatedExpr could be a workaround for #14374 (on user's side). But the above behavior means it won't help.  
