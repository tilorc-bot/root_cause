# 20678: real root of (-1)^(2/3)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20678](https://github.com/sympy/sympy/issues/20678) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-12-27 |
| **Updated** | 2022-01-21 |

## Body

```python
>> eq = parse_expr('(-1) ** (2/3)')
(-1)**(2/3)
>> real_root(eq)
(-1)**(2/3)
>> real_root(eq).evalf()
-0.5 + 0.866025403784439*I
```
How i can get `1`?
[wolfram](https://www.wolframalpha.com/input/?i=%28-1%29%5E%282%2F3%29&assumption=%22%5E%22+-%3E+%22Real%22) can do this.

Thank you!

________
cf #19828
