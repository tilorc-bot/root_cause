# 15158: Separate Latex representation of Symbol from its name

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15158](https://github.com/sympy/sympy/issues/15158) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-08-28 |
| **Updated** | 2026-01-25 |

## Body

The current Latex printer does a pretty good job of automatically finding a reasonable representation for a Symbol based on its name, but if a user wants more precise control they are essentially forced to write explicit Latex in the Symbol's name. Because the Symbol primarily functions as a unique (string-based) key, this can make other things more complex than they need to be. I think it would be useful to set the Latex representation independently.

I can see two solutions: the first would be to fix this specific problem by just giving `Symbol` a new parameter and attribute for Latex specifically. A more general one might be to supply a dictionary of printed values keyed by print method.

If this sounds like a good idea I can submit a PR.
