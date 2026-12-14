# 23286: LaTeX spacing around brackets is off

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23286](https://github.com/sympy/sympy/issues/23286) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2022-03-24 |
| **Updated** | 2022-04-02 |

## Body

```python
>>> from sympy import *
>>> print(printing.latex(sin(3)))
\sin{\left(3 \right)}
```
If we now put this into LaTeX:
```latex
\documentclass{article}
\begin{document}
\[\sin(3)\] % comparison
\[\sin{\left(3 \right)}\]
\end{document}
```
we get this output:
![test](https://i.imgur.com/rOgpiIP.png)
There is too much space between ‘sin’ and the brackets. [This is caused by `\left` and `\right`.](https://tex.stackexchange.com/a/173740/200616) There are some possible solutions discussed [here](https://tex.stackexchange.com/questions/2607/spacing-around-left-and-right/2610#2610). Without extra packages, the most feasible is probably to replace all `\left(`s with `\mathopen{}\left(`s and all `\right)`s with `\right)\mathclose{}`s (and the same with other bracket types). This makes the LaTeX source less human-readable, but it may be possible to mitigate this it by not using automatic bracket sizing in some cases where it is known to be unnecessary.
