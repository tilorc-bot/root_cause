# 21629: 'symbols' docs should be more specific

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21629](https://github.com/sympy/sympy/issues/21629) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2021-06-17 |
| **Updated** | 2021-06-17 |

## Body

The following suggestion reflects the observed obstacles when teaching Sympy to my students (and e.g. [this SO question](https://stackoverflow.com/questions/12796814/sympy-simplifying-square-roots-of-squares)):

The [symbols documentation](https://docs.sympy.org/latest/modules/core.html#symbols) should state that the generated symbols are assumed to be complex by default (as mentioned [somewhere in the Gotchas](https://docs.sympy.org/latest/gotchas.html#keyword-arguments)). It should also explicitly (and systematically – not just casually in examples) list all the possible assumptions that can be set via optional parameters like `integer=True`, `real=True`, `positive=True`, `negative=True`, `commutative=False`. (Are these all? Also: can they be set to False?)

Or is there a better place where this information can already be found?

(I can try a PR if my suggested change makes sense.)
