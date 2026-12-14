# 21374: Look into using cachegrind so we can run benchmarks on CI

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21374](https://github.com/sympy/sympy/issues/21374) |
| **State** | open |
| **Labels** | `GitHub Actions`, `Performance` |
| **Opened** | 2021-04-24 |
| **Updated** | 2026-02-27 |

## Body

I came across this blog post, which claims that one can use tools like cachegrind to run benchmarks on noisy CI and still get consistent results. https://pythonspeed.com/articles/consistent-benchmarking-in-ci/

We should see if it is hard to do, and works for the SymPy benchmarks.
