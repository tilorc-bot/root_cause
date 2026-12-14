# 15829: Spacing around example code blocks in the Sphinx docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15829](https://github.com/sympy/sympy/issues/15829) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2019-01-22 |
| **Updated** | 2019-02-14 |

## Body

In the example code blocks in the Sphinx docs, there is an empty line above the example block, but not below it. For example (from the ODE docs):

<img width="912" alt="screen shot 2019-01-22 at 4 19 30 pm" src="https://user-images.githubusercontent.com/71486/51572082-87c4e680-1e61-11e9-9feb-b7af86fd4c96.png">

This issue only seems to happen with code that is pulled in from a docstring. For example, the examples tutorial, which are written directly in rst, do not have this issue:

<img width="904" alt="screen shot 2019-01-22 at 4 18 36 pm" src="https://user-images.githubusercontent.com/71486/51572088-8c899a80-1e61-11e9-93f5-75706c2c9d89.png">

So this is possibly an issue with the numpydoc/docscrape extensions. 
