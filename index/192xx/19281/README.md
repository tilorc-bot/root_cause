# 19281: `simplify()` doesn't call `_eval_simplify` on sub-expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19281](https://github.com/sympy/sympy/issues/19281) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-05-09 |
| **Updated** | 2022-06-09 |

## Body

I think the `recursive` change should be done in a separate pull request. To me, the fact that simplify() doesn't call `_eval_simplify` on subexpressions is a bug that should be fixed. I'm unconvinced we need a flag for it.

The _eval_simplify flags change looks fine to me. It would break API if someone implemented the method without using `**kwargs`, but since many args are already passed, I think that most people would do this anyway, and it looks like everywhere in the codebase already does this. 

The documentation I think should focus on `_eval_simplify` itself. The fact that it can accept options is a minor detail. More important is the fact that it exists at all, and it receives *all* flags from simplify, including extra ones. 

By the way, this might be a good opportunity to make the existing options to `simplify()` keyword only https://github.com/sympy/sympy/issues/17944.

_Originally posted by @asmeurer in https://github.com/sympy/sympy/pull/18397#issuecomment-577904003_
