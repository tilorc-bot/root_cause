# 28199: Remove or refactor the Routh-Hurwitz table

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28199](https://github.com/sympy/sympy/issues/28199) |
| **State** | open |
| **Labels** | `physics.control`, `polys` |
| **Opened** | 2025-07-01 |
| **Updated** | 2026-10-08 |

## Body

In PR #28021 a lot of things have been discussed.
One of them is the `RouthHurwitz` class.
In that PR, a new algorithm has been proposed to compute the conditions for a polynomial to have all roots with negative real parts, which makes the Routh-Hurwitz table itself somewhat redundant.

Here’s what I’d like to discuss:
- Do we want to keep the class, or should we just remove it?

In case we decide to keep the class, I’d like to point out that I originally wrote it inheriting from `Matrix`, which was a bad idea (see the explanation here: https://github.com/sympy/sympy/pull/28021#issuecomment-3005395901).
So, the class should be refactored.

Regarding the first question, I don’t have a strong opinion.
The class can’t really be used generally with symbolic coefficients, because it’s impossible to check every possibility in the rows. We would need to find conditions to handle cases where there are 1, 2, …, n consecutive zeros in the same row, and build a different matrix for each possibility.
Maybe there is a way to solve this issue, but I don’t think the effort required would justify the usefulness of the matrix.

The only argument I see in favor of keeping it is that it could be useful for educational purposes, since in some courses students are asked to construct the Routh-Hurwitz table manually. So it might still be useful for students, as it can help them confirm they’ve constructed the table correctly.
At this point, we could also consider providing an option to build the table either using the infinitesimal element method, or using the extended Routh table approach.
