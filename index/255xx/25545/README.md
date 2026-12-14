# 25545: theory: only use p for p prime

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25545](https://github.com/sympy/sympy/issues/25545) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2023-08-17 |
| **Updated** | 2023-08-19 |

## Body

for example, in is_primitive_root(a,p), p could be any integer. It's well established convention that p should be for primes, while n can be any integer. some of the functions use p to mean primes.
