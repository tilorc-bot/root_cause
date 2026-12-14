# 14156: Undefined functions are assumed to be of sub-exponential growth at infinity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14156](https://github.com/sympy/sympy/issues/14156) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2018-02-11 |
| **Updated** | 2018-02-11 |

## Body

```
>>> x = symbols('x')
>>> f = Function('f')
>>> limit(f(x)/exp(x), x, oo)
0
```
The problem appears to be in the `mrv` function: `mrv(f(x), x)` declares x to be the most rapidly varying subexpression of f(x). It should raise NotImplementedError instead, since there is no way to tell how rapidly f(x) varies. 

Some known functions indeed satisfy the condition that log|f(x)| / \log|x| has finite limit as x-> infinity, and for them the answer is correct. 

This sort of thing is responsible for #13750 and probably #14072. 

