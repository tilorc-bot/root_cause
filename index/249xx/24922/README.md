# 24922: SymPy-specific linting rules

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24922](https://github.com/sympy/sympy/issues/24922) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2023-03-16 |
| **Updated** | 2023-03-17 |

## Body

There are several SymPy-specific linting rules that we could apply to the codebase. These are things that only apply to SymPy itself, so there aren't really existing linters that would catch them.

Some ideas were discussed at https://github.com/sympy/sympy/issues/24508:

- Assigning symbol names to variables that do not match the name, like x, y = symbols('y x') (this should probably be banned in library code except in tests that specifically do that).

- Can we guard against misuse of three-valued logic in assumptions? For example, if not x.is_positive is almost always wrong, because it treats x.is_positive = None as a false case.

- Similarly, can we guard against calling bool on a potentially symbolic relational. It often occurs that users get a "TypeError: cannot determine truth value of Relational" because somewhere in the code did something like if x > 0 and only tested it against numeric x, but the codepath allowed for potentially symbolic x. This sort of check might only really be doable with type hints and a tool like mypy, though.

- In test_code_quality we have a check for .func is (probably the only test in there that can't be replaced with a pre-existing Ruff/flake8 check).

- Another idea I had would be to ban the use of the `random` module. All uses of random number generation in SymPy should go through `sympy.core.random` so that they make use of the common seed and do not poison the global `random` state.

Some of these might not actually be doable as static linting, but it's worth looking into it to see if they are. 
