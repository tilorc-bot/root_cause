# 7028: New assumptions handlers should use logic satisfiability as much as possible

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7028](https://github.com/sympy/sympy/issues/7028) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2013-07-07 |
| **Updated** | 2021-11-19 |

## Body

Looking at the new assumptions system, I think one major issue preventing its extensibility is the way the handlers are structured. The current way, you give the handlers the expression you are asking about, and the assumptions that were given (which might also include some global assumptions or assumptions set with "with assuming"). The handler then figures out from these if it is true.

The problem is, the handlers have to do a lot of logic this way (by logic, I mean predicate logic). Take for example the zero assumption, which I implemented at https://github.com/sympy/sympy/pull/2212 . The handler for Q.zero(Mul) is basically any(Q.zero(arg) for arg in expr.args).  Therefore, something like ask(Q.zero(x*y), Q.zero(x)) returns True.

But if you do ask(Q.zero(x*y), Q.zero(x) | Q.zero(y)), it doesn't work. This is because any() doesn't actually know about logic (actually, it uses fuzzy_or, but it's no different). It wants one of the items to be explicitly set to True. But in this case, we don't know that one is explicitly True, only that at least one is. 

This sort of logic could be done, but what ends up happening really quick is that each handler ends up reimplementing a little SAT solver (or it just isn't done generally, like the way it is now). A much better way, in my opinion, would be if the handlers returned logical expressions that are true and which it deems to be relevant to the question at hand. For example, the Mul zero handler would return Implies(Or(*[Q.zero(arg) for arg in expr.args]), Q.zero(expr)). It would then pass this information off to the SAT solver.

The tricky parts then would be, one, converting handler logic to actual predicate logic, and, two, deciding exactly what predicates to return (e.g., for x_y_z, when should it also return predicates for the sub-expressions x_y, x_z, and y*z?).  In fact, I think the whole structure of the handlers system should be dictated around the question of "what true facts are relevant to the assumptions I am dealing with?". This was clearly the aim of the current system, which answers that by saying "the facts are dictated by the assumptions you are asking about and the type of the expression you are asking it for".  This doesn't generalize well to all assumptions or expressions, as we have seen at https://github.com/sympy/sympy/pull/1907 . 

Another issue that will very likely come up is the speed of the SAT solving algorithm, but that can be addressed when we get to it, independently of the rest of the assumptions system.

Original issue for #7028: http://code.google.com/p/sympy/issues/detail?id=3929
Original author: https://code.google.com/u/asmeurer@gmail.com/

