# 14004: Replace antlr4 LaTeX parser?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14004](https://github.com/sympy/sympy/issues/14004) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2018-01-25 |
| **Updated** | 2022-03-18 |

## Body

> Probably needs some labels

If #13706 lands, there is at least a baseline for a (partially working) LaTeX parser. We can discuss a next-best (or best-of-n) replacement, as originally discussed on [latex2sympy](https://github.com/augustt198/latex2sympy/issues/1#issuecomment-349331543).

I did try out a [go at `ply`](https://github.com/bollwyvl/sympy/blob/feat/parse_latex_ply/sympy/parsing/_latex/_ply/parser.py), and feel like it is worth exploring further.

One more approach identified was [tex2py](https://github.com/alvinwan/tex2py).
