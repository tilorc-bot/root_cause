# 15343: Basic Expression Timeouts and Structure Rethink

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15343](https://github.com/sympy/sympy/issues/15343) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-10-04 |
| **Updated** | 2019-01-30 |

## Body

I have seen now several issues posted where SymPy failed to solve seemingly basic problems in a reasonable amount of time. I recognize that part of the problem is that it is difficult to generalize the concepts applied in these special cases, however, I think that another part of the problem is how we are representing code objects. Currently, expressions are represented by some operator applied recursively on other expressions. In many cases, this representation is, at the very least, inconvenient, and at worst it prohibits SymPy from recognizing certain relationships between expressions.

I would like to propose that a decent solution to this problem is to store many common types of expressions in other classes. Some of these classes may already exist, but are not being integrated with the representation of a generic expression during sympification. For example, parts could be stored as a Polynomial object rather than an Add operator with Multiply operands, themselves with Power expressions. This would allow for easier analysis in simplification, and performing tasks such as taking limits. [Issue #15282](https://github.com/sympy/sympy/issues/15282) illustrates my point. If the numerator/denominator were stored as polynomials, the usual "look at only leading terms" analysis could be easily performed. Viewed as a generic expression, it is difficult for SymPy to see this.

This also creates much more intuitive types of expressions to work with on a higher level rather than always having to follow the whole chain of operator calls. This would also probably speed up most computations, since there would be fewer recursive calls. The downside is that sympify would take a bit longer. One other large advantage is that expressions could be more easily simplified by simplifying their pieces, which are easier to think about and deal with.

Obviously this transformation will take a lot of thought and time, so I would like to propose that we create a new branch from master for this task. I can start considering how to best represent general expressions, but I do not have permissions to create new branches except in my fork. I will start there, for those interested: https://github.com/warnerjon12/sympy

Thank you for your contributions, keep up the good work.


