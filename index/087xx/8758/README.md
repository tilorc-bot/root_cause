# 8758: better trig simplification of cos/sin sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8758](https://github.com/sympy/sympy/issues/8758) |
| **State** | open |
| **Labels** | `Enhancement`, `simplify` |
| **Opened** | 2015-01-07 |
| **Updated** | 2017-10-15 |

## Body

```
>>> t = [cos(n*2*pi/7) + I*sin(n*2*pi/7) for n in (1,2)]
>>> d = [[i, simplify(i), simplify(i).rewrite(exp).expand(), i.rewrite(exp).expand()] for i in t]
>>> TableForm(d, alignments="^")
cos(2*pi/7) + I*sin(2*pi/7)        exp(2*I*pi/7)        exp(2*I*pi/7)   exp(2*I*pi/7)
-cos(3*pi/7) + I*sin(3*pi/7) -sin(pi/14) + I*cos(pi/14) I*exp(I*pi/14) -exp(-3*I*pi/7)
```

Perhaps the 2nd line should give results more similar to the first line in the Table.

