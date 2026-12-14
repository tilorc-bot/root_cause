# 28191: Improve testing for assumptions subsystems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28191](https://github.com/sympy/sympy/issues/28191) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-06-29 |
| **Updated** | 2025-07-12 |

## Body

SymPy uses multiple approaches to answering assumptions queries. There are the old assumptions which use a rete/forward chaining based approach in combination with recursive handlers, and the new assumptions which use a mix of approaches—recursive handlers, a SAT solver based approach, and also some heuristic approaches.

Currently, the old and new assumptions systems are tested completely separately. Additionally, there is not extensive testing for each subsystem used in the new assumptions. In effect, the code coverage of the new assumptions is quite poor despite there being a lot of tests. This is because subtle changes to a query can alter which of the substems in the new assumptions is used. So one subsystem might correctly answer a particular query, hiding that another would have given an incorrect result.

Ideally, every single test would be checked against both the old and new assumptions and all of the subsystems within the new assumptions. There are several factors that would complicate any attempt to implement this:
- The API of the old assumptions is limited so it’s not actually possible to test it on many of the tests for the new assumptions. So some of the tests for the new assumptions can’t be used as tests for the old assumptions.
- There are some tests of the form `assert ask(...,...) is None` that would ideally give True/False. These tests exist so that we’re more aware when these sorts of behaviors change. 
- Different approaches/subsystems can handle different sets of cases. For example, there are queries that `ask` gives None for but the old assumptions are able to conclude False or True and vice versa. 

