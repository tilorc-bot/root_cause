# 23071: `init_printing()` kwarg `wrap_line` should wrap long latex expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23071](https://github.com/sympy/sympy/issues/23071) |
| **State** | open |
| **Labels** | `IPython` |
| **Opened** | 2022-02-13 |
| **Updated** | 2022-02-27 |

## Body

Using `init_printing(use_latex='mathjax') here is an example output in Sphinx from a jupyter-sphinx page:
![image](https://user-images.githubusercontent.com/276007/153759931-aa2214bd-4788-484f-9e4e-0d985894fecd.png)

In a regular jupyter notebook here is the output:

![image](https://user-images.githubusercontent.com/276007/153760038-7ca74584-7d48-47d9-84dd-707c802784ba.png)

So the equation sort of wraps in jupyter notebook but once converted to an rst file by jupyter-sphinx and then rendered with sphinx, there is no wrapping at all.

This could be a bug in jupyter-sphinx, but also the kwarg `wrap_line` should maybe make use of this `multiline_latex()` function introduced in https://github.com/sympy/sympy/pull/15944.

But maybe there is a setting from sympy's side that could get this to work that I don't know about.

