# 19685: Simplification of Sums with the same symbolic, but offsett, upper and lower bounds in cases where the sums can not be unwrapped

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19685](https://github.com/sympy/sympy/issues/19685) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-07-01 |
| **Updated** | 2020-09-28 |

## Body

Having recently started using SymPy, Ive stumbled into what seems like a limitation. It seems SymPy is unable to simplify the following expression anyfurther, or solve it for any of the variables.

<img src="https://render.githubusercontent.com/render/math?math=\sum_{i=0}^{n}{x_i} - \sum_{i=0}^{n-1}{x_i}">

which of corse can be simplified to <img src="https://render.githubusercontent.com/render/math?math=x_n">
The same is true for for identical upper bound, but offset lower(i.e <img src="https://render.githubusercontent.com/render/math?math=\sum_{i=0}^{n}{x_i} - \sum_{i=1}^{n}{x_i}">), and for function terms instead of indexed variables.(<img src="https://render.githubusercontent.com/render/math?math=\sum_{i=0}^{n}{x(i)} - \sum_{i}^{n-1}{x(i)}">)

I am neither familier enough with Python, Sympy or CAS systems to embark on this myself, and I understand this might be more challanging to impliment than it seems, but thought I'd throw this feature request out there.
