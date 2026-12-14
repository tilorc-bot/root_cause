# 25285: Clarifying old and new assumptions in documentation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25285](https://github.com/sympy/sympy/issues/25285) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-06-23 |
| **Updated** | 2023-06-23 |

## Body

As a new user, I had some difficult figuring out the assumptions systems and had some ideas that could make things clearer for someone starting out.

The first place in the documentation that I came across was [How-to Guides -> Assumptions](https://docs.sympy.org/latest/guides/assumptions.html). At the top of this page, there is a note:

> This page describes the core assumptions system also often referred to as the “old assumptions” system. There is also a “new assumptions” system which is described elsewhere. Note that the system described here is actually the system that is widely used in SymPy. The “new assumptions” system is not really used anywhere in SymPy yet and the “old assumptions” system will not be removed. At the time of writing (SymPy 1.7) it is still recommended for users to use the old assumption system.

The note mentions that the old system is recommended as of v1.7 which is a few years out of date. Is this still the recommendation for current versions, and if so, could this be changed to reflect that?

The note also says the new system "is described elsewhere". It is unclear to me where this is referring to. If there is another page with a description of the new system, could that be linked here? The only sections I found explaining the new system were in the Glossary and API Reference.

The main place I found a description of the new system is in [Explanations -> Glossary](https://docs.sympy.org/latest/explanation/glossary.html). It took a little digging to find this but it really clarified a lot for me. The Assumptions entry has this explanation:

> SymPy has two separate assumptions systems, which are closely related to one another. In the first, which is sometimes called the “old assumptions” because it is older, assumptions are assumed on [Symbol](https://docs.sympy.org/latest/explanation/glossary.html#term-Symbol) objects and queried with [is_*](https://docs.sympy.org/latest/explanation/glossary.html#term-is_) attributes. In the second, which is sometimes called the “new assumptions”, assumptions are assumed using separate predicate objects like Q.positive and queried using the [ask()](https://docs.sympy.org/latest/modules/assumptions/ask.html#sympy.assumptions.ask.ask) function. The newer assumptions system is able to support more complex queries, but is also not as well developed as the older one. Most users of SymPy should prefer the older assumptions system at this time.

Maybe a brief description of the new system like this could be included in the How-to Guide? This way new users are aware that if they see `Q` or `ask()` elsewhere that that is a component of the new system.

I also found the API Reference section a little confusing as well. From what I understand, the old assumptions system is described inside of [API Reference -> Basics -> Core](https://docs.sympy.org/latest/modules/core.html#module-sympy.core.assumptions) while the new assumptions system is described under [API Reference -> Basics -> Assumptions](https://docs.sympy.org/latest/modules/assumptions/index.html). This second page is easier to find as it has its own header and is where I first checked after reading the How-to Guide which was confusing as it was for a different system. Maybe there should be a note on these pages explaining which system they are describing with a cross reference to the section for the other system? Maybe these sections could be linked in the Assumptions How-to Guide?
