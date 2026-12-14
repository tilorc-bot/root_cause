# 13317: Add description to symbols class

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13317](https://github.com/sympy/sympy/issues/13317) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-09-15 |
| **Updated** | 2019-02-28 |

## Body

I think this would be an important and easy addition to the symbols class and comes from the following stackexchange thread https://stackoverflow.com/questions/46021227/possible-to-add-descriptions-to-symbols-in-sympy.

The idea is to add a description attribute to the Symbol class as shown in the link above to allow user to give physical description of each symbol. The implementation shown in the post above works fine if the user wants to define 1 or 2 symbols but falls apart for large quantities of symbols using the symbols() method. It would be good to make the description attribute an inherent part of the symbol class such that this method would create symbols all containing this attribute. The user would then be able to set all (or some) of the descriptions _after_ declaring the symbols...


