# 24534: Sphinx gives reference errors for TypeVar

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24534](https://github.com/sympy/sympy/issues/24534) |
| **State** | open |
| **Labels** | `Documentation`, `typing` |
| **Opened** | 2023-01-16 |
| **Updated** | 2026-02-16 |

## Body

I have attempted to use type annotations, despite some controversy, for new features, 
to try out that how well-typed generics can help efficiently build the general and robust features.

https://app.circleci.com/pipelines/github/sympy/sympy/3400/workflows/b2adc4f6-c570-4e3f-93c5-8e1679d02018/jobs/3361

However, I discovered that there is a problem of documentation that `TypeVar` is somewhat comprehended as `:py:class:` and
giving the warnings `WARNING: py:class reference target not found:`
I'm not sure that this is some issues with the upstream sphinx or extensions, or from our numpydoc fork.
