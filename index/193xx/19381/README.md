# 19381: latex(Array, mat_str="array") emits bad latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19381](https://github.com/sympy/sympy/issues/19381) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2020-05-20 |
| **Updated** | 2020-05-22 |

## Body

There is a bug in `sympy.printing.latex.LatexPrinter._print_NDimArray`:
```python
print(sympy.latex(sympy.Array([[[1]]]), mat_str='array'))
```
gives
```latex
\left[\begin{array}\left[\left[\begin{array}1\end{array}\right]\right]\end{array}\right]
```
This should be
```latex
\left[\begin{array}{c}\left[\left[\begin{array}1\end{array}\right]\right]\end{array}\right]
```

Otherwise the `1` is swallowed as an argument to the align environment.
