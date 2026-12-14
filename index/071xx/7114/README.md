# 7114: variable appearing after semicolon in sympy live isn't printed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7114](https://github.com/sympy/sympy/issues/7114) |
| **State** | open |
| **Labels** | `SymPy Live` |
| **Opened** | 2013-09-12 |
| **Updated** | 2019-04-16 |

## Body

using ";" followed by a variable name does not print the variable -- you have to explicitly say "print"
```python
>>> ans=expand(f(x+a)-f(a)); ans
>>> ans
...
>>> ok=ok+1;print ok
-x*(2*a + x + 2) + 1
```
