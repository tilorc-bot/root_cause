# 29305: Optimize space complexity of PowerSet iterator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29305](https://github.com/sympy/sympy/issues/29305) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2026-03-03 |
| **Updated** | 2026-04-08 |

## Body


 Issue: Optimize space complexity of PowerSet iterator
 
 Current Behavior:
 - The __iter__ method in PowerSet stores all previously generated subsets in a list (`found`). For a finite set of size n, this requires storing
    2^n subsets in memory.
 
  Problem:
 * This leads to O(2^n) space complexity, which is unnecessary since  the method is a generator and could yield subsets lazily without storing all   intermediate results.

 
  Proposed Improvement:
   * Refactor the iterator to generate subsets using a bitmask-based approach or itertools-like combinatorial generation.

  Expected Benefits:
 * Reduce auxiliary space from O(2^n) to O(n)
 * Improve scalability for larger finite sets
 * Maintain lazy evaluation semantics
 
