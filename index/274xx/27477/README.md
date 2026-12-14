# 27477: new assumptions: Improve speed by using incremental SAT solver

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27477](https://github.com/sympy/sympy/issues/27477) |
| **State** | open |
| **Labels** | `assumptions`, `assumptions.satask` |
| **Opened** | 2025-01-14 |
| **Updated** | 2025-06-23 |

## Body

I believe using an incremental SAT solver could potentially up to double the speed of `satask`, the main bottleneck in speed for the new assumptions. In practice, I would expect smaller but still large speed gains. 

## An example explaining how `satask` works

Suppose you have some variable `x` which you know must be prime or positive and you want to know if it’s negative. To determine this, you could use the new assumptions by calling `ask(Q.negative(x), Q.prime(x) | Q.positive)`. As this is a simple query, `ask` will be able to determine that it is false without relying on satask. However, for the sake of this explanation, suppose it were to call `satask` to answer this query.  `satask` will construct two boolean formulas. One that is satisfiable if it’s possible for the proposition, `Q.negative(x)`,  to be true, and one that’s satisfiable if it’s possible for the proposition to be false. In this example, we’ll get the following two boolean formulas:

F1 = Q.negative(x) & Q.prime(x) | Q.positive(x) & rules
F2 = ~Q.negative(x) & Q.prime(x) | Q.positive(x) & rules

Here “rules” is a large formula that captures many of SymPy’s rules about predicates. If F1 and F2 are both satisfiable, `satask` returns None. If F1 is satisfiable but F2 isn’t, then it returns True. If F2 is satisfiable but F1 isn’t, it returns False. Otherwise, the assumptions are inconsistent and it raises an exception. 

In this case, because of the rules, SymPy’s SAT solver will determine that F1 can not be satisfied but F2 can be. That’s because one of the rules is that a variable can’t be both positive and negative and another says that prime variables must be positive. From these results `satask` is able to determine that the query `Q.negative(x)` is false.

## How an incremental SAT solver could speed things up

As things currently work, the SAT solver checks the satisfiability of F1 and F2 completely separately. Even if F1 and F2 are almost exactly the same, it doesn’t share any of the work between calls. And F1 and F2 are indeed very similar; they share the same rules and assumptions subformulas. Because of the similarities between F1 and F2, using an incremental SAT solver would help prevent repeated work. 

If we had an incremental SAT solver we could start by checking the consistency of the assumptions by checking the satisfiability of a formula only involving the rules and assumptions:

F0 =  assumptions & rules

If F0 is unsatisfiable, we know that the assumptions are inconsistent and we can raise an exception without even bothering to check the satisfiability of F1 or F2. Otherwise, we can save the state of the SAT solver after it shows F0 is satisfiable. Then, when we check the satisfiability of F1 and F2, we can start at the state the SAT solver left off at after showing F0 was satisfiable. 

All that needs to be implement is the following new functionality for the SAT solver:
- to set checkpoints and backtrack to them
- add additional constraints 

