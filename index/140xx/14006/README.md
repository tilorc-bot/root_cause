# 14006: Perform roundtrip testing of printing.latex and parsing.latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14006](https://github.com/sympy/sympy/issues/14006) |
| **State** | open |
| **Labels** | `Testing`, `parsing.latex`, `printing` |
| **Opened** | 2018-01-25 |
| **Updated** | 2020-05-17 |

## Body

With either an integration of test fixtures between the two code trees, or some new approach, we should be able to make some assertions about the durability of expressions from sympy to latex and back, and at least provide better documentation about the limitations. This was also suggested on the [upstream](https://github.com/augustt198/latex2sympy/issues/11).

### Protoype: hypothesis
Here is a very hacky look at a hypothesis-based process using the #13706 branch from git (likely to break). Please also forgive my rough handling of much of the API!

https://mybinder.org/v2/gh/bollwyvl/sympy-latex-hypothesis/master?urlpath=lab

...because it's non-deterministic, you might see either an error about `\right` and `\left` a la #14005, or `1.0 \cdot 10^{1}` or another few, minimal cases.
