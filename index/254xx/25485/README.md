# 25485: New Assumptions: Redesign to be more like an SMT solver

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25485](https://github.com/sympy/sympy/issues/25485) |
| **State** | open |
| **Labels** | `assumptions`, `assumptions.satask` |
| **Opened** | 2023-08-09 |
| **Updated** | 2025-06-23 |

## Body

When my GSoC work is complete, if everything goes according to plan, the reflexive, symmetric, and transitive properties of equality should be implemented. However, it's not really within the scope of my project to implement the substitution property of equality.

If we know `Q.eq(x, y)` and some property holds for x, then it should also hold for y. For example:
```python
from sympy import Q, ask
from sympy.abc import x, y
ask(Q.real(y), Q.eq(x, y) & Q.real(x)) # should return True
ask(Q.imaginary(y), Q.eq(x, y) & Q.real(x)) # should return False
```

Unfortunately, the new assumptions are not designed in a way where it's easy to implement this feature. Take note of the second example as it demonstrates the sort of example that could not be handled with the current system. Also consider that any solution would have to work for examples with "ors" in addition to "ands".

My intention behind writing this issue is to start a conversation on how the new assumptions could be redesigned so that implementing this feature would be more straightforward and also to make them faster. I'd like to pass on my some relevant things I've learned about SMT solvers and why I believe the new assumptions need a redesign if this feature is to be implemented. 

I think this issue could be a useful reference for GSoC contributors who want to continue working on the new assumptions. However, I’ll be assuming some familiarity with topics such as SAT solvers and conjunctive normal form. 

## Theories and SMT solvers

SMT solvers are SAT solvers that are generalized to understand some "theory" or a set of "theories". For example, in my GSoC work I am extending the current SAT solver to understand inequalities by adding a theory for Linear Real Arithmetic or "LRA" for short. To implement the substitution property of equality I believe you would need a theory referred to as Equality + Uninterpreted Functions or "EUF" for short. 

But how does a theory solver work and how would it interact with a SAT solver?

The SAT solver takes a CNF formula and finds some assignment for each of the variables. Then you have your theory solvers check the assignment. If the theory solvers think it's satisfiable, then you're done. Otherwise, the theory solver generates a conflict clause that explains why the assignment does work. To ensure efficiency, this conflict clause should be minimal, meaning that there don't exist any smaller conflict clauses that could have been returned. 

I'll give you an example. Suppose we want to check if the following CNF is satisfiable: 
```
(x > 3 |  y > 3) & (x < 2) & (z > 4)
```
We can pass it to a SAT solver and it'll give us some assignment:
```
(x > 3): True
(y > 3): False
(x < 2): True
(z < 4): True
```
Now we can pass this to a LRA theory solver which will tell us that this particular assignment is not satisfiable. A crappy theory solver might give us this conflict clause:
```
~(x > 3) | (y > 3) | ~(x < 2) | ~(z < 4)
```
We could then add this clause to the original CNF formula to get:
```
(x > 3 |  y > 3) & (x < 2) & (z > 4)  & (~(x > 3) | (y > 3) | ~(x < 2) | ~(z < 4))
```
And then we would pass this new formula to the SAT solver to get a new assignment. And this process would work; the SAT solver would know not to give us the same bad assignment again. However we might also have to add a conflict clause prohibiting this assignment and some others:
```
(x > 3): True
(y > 3): False
(x < 2): True
(z < 4): False
```
We can avoid unnecessary work by using a good theory solver, one that generates minimal conflict clauses. In this case, such a theory solver would give us `~(x > 3) | ~(x < 2)`. This is a minimal conflict clause: it's not possible to generate another, smaller conflict clause that our theory solver would also recognize as unsatisfiable. 

## Why a redesign is required and why it it might speed up the new assumptions

First, an explanation of how the new assumptions work is necessary. I’ll be oversimplifying in the interest of time and also because I don’t understand every little detail of the new assumptions myself. 

Suppose we are evaluating the following: `ask(Q.real(y), Q.eq(x, y) & Q.real(x))`. This involves checking if each of the following are satisfiable:
```
Q.real(y) & Q.eq(x, y) & Q.real(x)
and
Q.real(y) & ~ (Q.eq(x, y) & Q.real(x))
```
Let’s just think about how we check if our boolean formula, `Q.real(y) & Q.eq(x, y) & Q.real(x)`, is satisfiable. What we’ll do is frame this problem in a way that our sat solver will understand. Our approach will be to add a bunch of clauses to our boolean formula that add facts about our predicate.

For example, we’ll want to add the fact that for some expression, expr, if we know Q.real(expr), then we can’t also have Q.imaginary(expr). This fact isn’t directly relevant to the specific problem we have, but the new assumptions work by adding all clauses to represent all possible facts we care about. For a full list of the facts used in the new assumptions, see [facts.py](https://github.com/sympy/sympy/blob/a76b02fcd3a8b7f79b3a88df50c19eb7aee33c17/sympy/assumptions/facts.py). (Note that some “facts” such as Q.positive(expr**3) & Q.real(expr) implies Q.positive(expr) are handled a bit differently and not from facts.py.).

```python
from sympy.assumptions.ask_generated import get_all_known_facts
get_all_known_facts() # returns a CNF formula containing all the facts from [facts.py](https://github.com/sympy/sympy/blob/a76b02fcd3a8b7f79b3a88df50c19eb7aee33c17/sympy/assumptions/facts.py)
```

Anyway, we need to add the facts from facts.py twice: once for x and once for y. We’ll end up adding dozens in this case (but often hundreds) of clauses to `Q.real(y) & Q.eq(x, y) & Q.real(x)`. We would then pass the resulting formula to a sat solver to check if it's satisfiable. 

So how could we implement the substitution property of equality?

One way would be to add a bunch of clauses until the facts of x and y are the same. But that has a problem: Q.eq(x, y) might not necessarily always be true. Alright then, you could add a bunch of clauses that make the facts about x and y the same conditional on Q.eq(x, y) being true. That would probably be complicated to get working, but I think it would work at the cost of making the CNF formula given to the sat solver much bigger. 

Maybe there's a better way. And maybe, along the way we could also avoid making massive boolean formula. 

## A better approach 

Now, I should preface this by saying I’m not 100% sure this is a good idea. It’s possible that when working out the finer details of my ideas, they would turn out to be impractical. That being said, I think they’re worth considering because, in addition to making implementing a theory of equality more practical, they should also speed up the new assumptions in general. 

If you think about it, ask is currently an SMT solver—just one that’s not designed how SMT solvers are usually defined. The theory it operates over is defined in facts.py, the predicate handlers, and sathandlers.py. Let’s call this theory a SymPy theory, because I’m not sure what else to call it.  My idea is that the new assumptions should be more like an SMT solver. I’ll go through an example to demonstrate what I mean. 

Suppose we want to check if `Q.imaginary(y) & Q.eq(x, y) & Q.real(x)` is satisfiable. Then under my approach, instead of adding a bunch of clauses, you would just give this to a SAT solver and get an assignment. With this particular boolean formula, there’s only one possibility:
```
Q.imaginary(y): True
Q.eq(x, y): True
Q.real(x): True
``` 
Next we would give this assignment to a theory solver. Well, actually, there would need to be multiple theory solvers working together: one for a theory of equality, one for a theory of linear real arithmetic, and one “SymPy Theory”.  For this particular example, the theory of equality and the “SymPy Theory” would need to work together. (There exist many resources that explain how multiple theories can be used in conjunction. I’ve linked one of them at the end of this issue). 

Together, the SymPy theory and the theory of equality would find that the assignment given above is unsatisfiable and generate a conflict clause. In this case the conflict clause would be:
``` 
~Q.imaginary(y) | ~Q.eq(x, y) | ~Q.real(x)
```
After adding the conflict clause to the original formula, we would pass the resulting formula to the sat solver. With the added conflict clause, we would find that the original formula was unsatisfiable; x and y can’t be both imaginary and real. 

Now developing a theory solver for the “SymPy Theory” is the tricky part I’m not sure how to do. Perhaps this could be done with calls to a SAT solver. Or maybe there’s some way to solve an equisatisfiable graph problem. You would need something that could take a conjunction of predicates about SymPy expressions and tell if they’re satisfiable or not and crucially generate a minimal conflict clause. If the theory solver can have an internal state that backtracks with the SAT solver, that would be ideal. 

I believe such a redesign would make the new assumptions more in line with the existing literature about SMT solvers which would make them faster and implementing a theory of equality more straightforward. Now, I don't have any proof such a design would be faster. However, we would no longer need to generate very large boolean formulas. Another benefit to this approach would be that you could give explanations to the users of ask why a particular query was unsatisfiable: the generated conflict clauses. It's also possible I'm missing something critical and there's a much easier way to go about all of this.

## Further Reading

I got a lot of my understanding of SMT solvers from the following power point presentation:

Part 1: DPLL(T) for SMT, Andrew Reynolds
VTSA summer school August 1, 2017
https://resources.mpi-inf.mpg.de/departments/rg1/conferences/vtsa17/slides/reynolds-vtsa-part1.pdf 

It also might be a good idea to try to investigate if and how other CAS solve related problems.

Here are some links to issues and PR that discuss recent improvements in the speed of the new assumptions and what the (possibly still) current bottle necks are:
-  https://github.com/sympy/sympy/issues/17066
-  https://github.com/sympy/sympy/pull/11789


misc. links
- https://cs.stackexchange.com/questions/95491/how-a-smt-sat-solver-generates-valuations-for-this-example
