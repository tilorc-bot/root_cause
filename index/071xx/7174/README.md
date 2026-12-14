# 7174: More efficient to_cnf

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7174](https://github.com/sympy/sympy/issues/7174) |
| **State** | open |
| **Labels** | `assumptions`, `imported`, `logic` |
| **Opened** | 2013-10-28 |
| **Updated** | 2026-09-15 |

## Body

to_cnf needs to be more efficient. For some expressions, it takes forever and produces huge expressions, which tend to have tons of unnecessary clauses (lots of x | ~x). 

I googled, and http://gauss.ececs.uc.edu/Courses/c626/lectures/BDD/st.pdf looks like it might be an algorithm. Any kind of optimization would probably help. Right now, it just does the naive distribution.
