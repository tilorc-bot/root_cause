# 25375: ask: Should we combine assumptions and assumptions context into one variable?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25375](https://github.com/sympy/sympy/issues/25375) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-16 |
| **Updated** | 2025-03-10 |

## Body

`ask` currently takes three arguments:
https://github.com/sympy/sympy/blob/f7118848141a4648d14c12cde9e34547030b357e/sympy/assumptions/ask.py#L362

`context` is for assumptions passed through the `with assuming` context manager. Assumptions from `assumptions` and `context` should always be treated identically, so it would make sense to combine them into one variable. However, this is not done. Instead, many functions including `satask` and `get_all_relevant_facts` are passed both as input:
https://github.com/sympy/sympy/blob/f7118848141a4648d14c12cde9e34547030b357e/sympy/assumptions/ask.py#L499

By not combining `assumptions` and `context` this makes the code more complicated than it needs to be. It also increases the likelihood of bugs resulting from the assumptions from `assumptions` and `context` being treated differently such as issue #25200.

Simply adding a line to combine these two variables at the start of `ask` would not work because `ask` is called recursively. However, this can be avoided by splitting ask into an external function and an internal function: the external function would be used for preprocessing such as combing `assumptions` and `context`, and the internal function would be used for recursive calls.

This would also be an opportunity to perform other preprocessing such as what's described in issue #25345. 
