# 23625: Documentation for customizing series expansion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23625](https://github.com/sympy/sympy/issues/23625) |
| **State** | open |
| **Labels** | `Documentation`, `series` |
| **Opened** | 2022-06-14 |
| **Updated** | 2022-07-14 |

## Body

In https://github.com/sympy/sympy/pull/23488, I have a guide for writing custom functions. However, I have omitted the part about how to define series expansions. This is quite complicated as there are several functions that can be implemented related to series expansion, including

- `taylor_term`
- `_eval_nseries`
- `_eval_lseries`
- `_eval_aseries`
- `_eval_as_leading_term`

(I don't know if I missed any)

I'm not as familiar with the series expansion so I'm not sure what all these methods do, which are the most important to implement, or what sorts of important constraints they should follow (e.g., there is a comment at the top of sympy/functions/elementary/exponential.py that suggests that `_eval_nseries` must follow some constraints to work properly with gruntz). 

So it would be helpful if someone more familiar with the series module could clear these things up, or even write the guide themselves. If I do it, I will need to spend some time studying the module to understand everything. 

If the guide is sufficiently large, it can be a separate guide. Otherwise, it can be included in the custom functions guide. 

CC @jksuom @anutosh491 @0sidharth 
