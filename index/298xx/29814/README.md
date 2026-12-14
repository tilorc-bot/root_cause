# 29814: The docstring style guide has no guidance for class attributes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29814](https://github.com/sympy/sympy/issues/29814) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2026-05-30 |
| **Updated** | 2026-11-12 |

## Body

There are classes in SymPy which have attributes and the numpydoc style guide gives guidance on how to document the attributes in the class docstring, but our style guide does not offer any recommendations for this.

numpydoc guidance: https://numpydoc.readthedocs.io/en/latest/format.html#documenting-classes

Many SymPy classes (most that are mathematical in nature) do not have attributes so maybe that explains why we have no guidance.

It would be helpful if we had guidance on this. Should we follow the numpydoc guide, for example?

This is a request to have some guidance for this added to our docstring style guide.
