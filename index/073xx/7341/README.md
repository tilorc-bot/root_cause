# 7341: parse_expr with implicit_multiplication_application fails when symbol is local

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7341](https://github.com/sympy/sympy/issues/7341) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2014-03-27 |
| **Updated** | 2021-04-10 |

## Body

Sympy installed from the current HEAD succeeds or gives me an error when I try to do

```
parse_expr("sin**2 x**2", local_dict=locals(),
           transformations=(standard_transformations +
                            (implicit_multiplication_application,)))
```

depending on whether or not `x` is defined in my local namespace.  If `x` _is_ defined, I get the following error:

```
  File "<string>", line 1
    sin (x **)**Integer (2 )Integer (2 )
             ^
SyntaxError: invalid syntax
```

I've gisted [a notebook](http://nbviewer.ipython.org/gist/anonymous/9811543) that demonstrates the problem more explicitly. 

Obviously, this is a MWE; my real use case has lots of fancy symbols I need to parse, which is why I need the local dict.

I wonder if this is related to issue #2589 and/or PR #2595.

