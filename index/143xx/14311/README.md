# 14311: Integral 1/(sin(x)**4 + cos(x)**4) can not be computed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14311](https://github.com/sympy/sympy/issues/14311) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-02-23 |
| **Updated** | 2018-02-24 |

## Body

```
>>> pprint(Integral(1/(sin(x)**4 + cos(x)**4), x))
⌠                     
⎮         1           
⎮ ───────────────── dx
⎮    4         4      
⎮ sin (x) + cos (x)   
⌡                     
```
`integrate(1/(sin(x)**4 + cos(x)**4), x)` hangs when evaluating on SymPy.

Wolfram Alpha is able to integrate the [expression](http://www.wolframalpha.com/input/?i=Integral(1%2F(sin(x)**4+%2B+cos(x)**4),+x)).

Updated on @Roland-Sands suggestion.
