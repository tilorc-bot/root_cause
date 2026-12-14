# 31627: Should we add Engel expansion in sympy.ntheory?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31627](https://github.com/sympy/sympy/issues/31627) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-08 |
| **Updated** | 2026-12-11 |

## Body

`sympy.ntheory` already has `continued_fraction` ( with `continued_fraction_iterator` to avoid generating terms indefinitely) and `egyptian_fraction`, so I was wondering whether **Engel** and **Pierce** expansions would be good additions.


- **Engel expansion:** represents a positive real number $x$ as a non-decreasing integer sequence $[a_1, a_2, \dots]$ where
  $$x = \frac{1}{a_1} + \frac{1}{a_1 a_2} + \frac{1}{a_1 a_2 a_3} + \cdots$$
- **Pierce expansion:** the alternating version for $x \in (0, 1)$, giving a strictly increasing sequence where
  $$x = \frac{1}{a_1} - \frac{1}{a_1 a_2} + \frac{1}{a_1 a_2 a_3} - \cdots$$

This was briefly brought up back in #18487 without a follow up PR. If this fits the scope of `sympy.ntheory`, I'd be happy to work on implementing it with some guidance.
