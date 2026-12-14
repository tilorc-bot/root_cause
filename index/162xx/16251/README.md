# 16251: Having an option to truncate large array printing.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16251](https://github.com/sympy/sympy/issues/16251) |
| **State** | open |
| **Labels** | `IPython`, `printing`, `printing.latex` |
| **Opened** | 2019-03-14 |
| **Updated** | 2024-02-28 |

## Body

<img src="https://user-images.githubusercontent.com/34944973/54325546-3279aa00-4646-11e9-9267-c6137fd4e658.png" width="512px">

For the Jupter workflow, often, such printing causes great slowdown, and even crashes.
However, for the latex representations, there is a natural way to express such large arrays in more compact form, like below.

<img src="https://user-images.githubusercontent.com/34944973/54325706-001c7c80-4647-11e9-9bf7-7e8bde3628df.png" width="256px">

And I believe that sympy's latex printer can do some work in the middle, to automatically trim some large arrays in printing, unless the user specifies it to print its full form.

For example, Mathematica automatically does some alternative representation for objects, that are expected to be slow to print.
<img src="https://user-images.githubusercontent.com/34944973/54326105-a61cb680-4648-11e9-8fdf-b70ee8cb87ee.png" width="512px">

Even though, Mathematica notebook's IO is different from Jupyter.
