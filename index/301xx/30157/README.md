# 30157: SATSolver: follow IPASIR standard

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30157](https://github.com/sympy/sympy/issues/30157) |
| **State** | open |
| **Labels** | `GSoC`, `logic`, `logic.algorithms` |
| **Opened** | 2026-07-27 |
| **Updated** | 2026-08-06 |

## Body

CaDiCaL is a sat solver with [a relatively well documented and well designed api](https://github.com/arminbiere/cadical/blob/master/src/cadical.hpp). It implements the [IPASIR standard](https://satcompetition.github.io/2020/track_incremental.html), the API for incremental SAT problems used by the official SAT competition. We should probably implement this standard ourselves. 

To implement #30121 we need the ability to:
1. Do root level propagation before doing any backtracking
2. Check the state of variable assignments after doing root level propagation and before doing any backtracking
3. Start doing a full solve after doing 1 and 2. 

`SATSolver` already implements `self._simplify()` which should do 1 and it should be possible to check `self.var_settings` to do 2. However, this is fairly informal. It should be possible to use a more standard API (probably IPASIR) and the ability to do this kind of incremental solving should be tested for. 

Only what is needed for #30121 should be implemented first. Following the full standard can wait until it's actually needed for something if ever. 

**part 1:** Implement only the things needed for
- https://github.com/sympy/sympy/issues/30155

**part 2:** Implement only the things needed for 
- https://github.com/sympy/sympy/issues/30206

**part 3–n** _Not yet decided_
