# 22392: latex includes extra parens around complex denominator of fraction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22392](https://github.com/sympy/sympy/issues/22392) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2021-10-31 |
| **Updated** | 2023-09-12 |

## Body

```python
>>> e = parse_latex(r'\frac{\sqrt{\left(\frac{x}{y}\right)}}{\sqrt{\left(\frac{y}{x}\right)}}')
ANTLR runtime and generated code versions disagree: 4.9.2!=4.7.2
ANTLR runtime and generated code versions disagree: 4.9.2!=4.7.2
>>> e
sqrt(x/y)/(sqrt(y/x))  <-- compare this with last line below
>>> e.args
(sqrt(x/y), 1/(sqrt(y/x)))
>>> e.func(*e.args)
sqrt(x/y)/sqrt(y/x)
```
parsing `\frac{a}{b}` is fine but `\frac{a}{\frac{b}{c}}` will show the issue, too.
