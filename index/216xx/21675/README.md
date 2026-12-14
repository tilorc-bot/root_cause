# 21675: some questions to parse_latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21675](https://github.com/sympy/sympy/issues/21675) |
| **State** | open |
| **Labels** | `parsing`, `parsing.latex` |
| **Opened** | 2021-06-28 |
| **Updated** | 2021-06-30 |

## Body

I have 2 questions about using sympy to parse latex.

1) how to get traversal on the expression trees for equations without symbols.

```
from sympy.parsing.latex import parse_latex
expr = parse_latex("\sqrt{(-5-7)^2 + (-2-3)^2} = 13")

def pre(expr):
  print(expr, expr.func, expr.args)
  for arg in expr.args:
    pre(arg)

pre(expr)
```
returns `true` instead of expressions. **how to return expression that can be used to build a algebraical tree?**

2 how to build algebraical trees with subtraction and division operator

```
expr = parse_latex("a-b")
```

the tree will be 
<pre>
     +
    /  \
  a     *
        / \
       b   -1
</pre>
**is there any method or codes to get the tree like**
<pre>
    -
   / \
  a   b
</pre>


