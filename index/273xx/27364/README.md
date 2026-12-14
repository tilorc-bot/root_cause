# 27364: Relational operators (e.g. LessThan) are not simplified: ( a <= Abs(a) ) should be True for real numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27364](https://github.com/sympy/sympy/issues/27364) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-12-12 |
| **Updated** | 2024-12-13 |

## Body

Relational operators seem to not be simplified or evaluated correctly; I tried a lot of stuff, but it always remains like this.
Can I make the following expressions work as I expect them?

Also, it would be nice to simplify them always to the "less" or "LessEqual" operator, as this seems like the more "unifiable" expression. Right now, it simplifies (and switches </>) to some other rule that I don't know yet, but probably it is an alphabetic order or so.

```python
import sympy

a = sympy.symbols('a', real=True)

print(sympy.simplify('Max(a, 1) >= a', locals={'a': a}))  # a <= Max(1, a), should be True.
print(sympy.simplify('a <= Abs(-a)', locals={'a': a}))  # -> a <= Abs(a), should be True
print(sympy.simplify('a <= Abs(a)', locals={'a': a}))  # -> a <= Abs(a), should be True
```

Output:
```
a <= Max(1, a)
a**2 - a >= 0
a <= Abs(a)
a <= Abs(a)
```
