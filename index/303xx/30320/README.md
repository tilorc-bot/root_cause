# 30320: Improve readability and add tests to watched literal code in `SATSolver.add `

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30320](https://github.com/sympy/sympy/issues/30320) |
| **State** | open |
| **Labels** | `logic.algorithms` |
| **Opened** | 2026-08-21 |
| **Updated** | 2026-08-31 |

## Body

https://github.com/sympy/sympy/blob/8454607030a5cb54ac5ca3d5a5126a876963e771/sympy/logic/algorithms/dpll2.py#L463-L478

I find the nested if statements a bit hard to read. There's probably a way to refactor this so the code is easier to follow. Also, I'm not sure all of four cases of the branching logic are tested for. 
