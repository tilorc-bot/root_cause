# 28520: docs: add a contributor guide section for performance benchmarking (how to run asv, interpret results, track regressions)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28520](https://github.com/sympy/sympy/issues/28520) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-10-31 |
| **Updated** | 2025-10-31 |

## Body

The SymPy contributor documentation currently lacks clear guidance on how to perform performance benchmarking using Airspeed Velocity (ASV). Since ASV is already used in the SymPy project to track performance changes, new contributors may find it difficult to run benchmarks locally, interpret results, or identify regressions introduced by their pull requests.

This issue proposes adding a new section in the Contributor Guide to explain how to:

Set up ASV (pip install asv)

Run benchmarks locally and for specific modules

Compare benchmark results across commits (asv compare master HEAD)

Interpret results (e.g., understanding ratio, std, etc.)

Preview reports (asv preview)

Detect and report regressions in PRs

This will help contributors understand the impact of their changes on SymPy’s performance and encourage performance-conscious development.

Suggested location:
doc/src/contributing/benchmarking.rst (linked in contributing/index.rst)

References:

ASV docs: https://asv.readthedocs.io/en/stable/

SymPy benchmarks: [benchmarks/](https://github.com/sympy/sympy/tree/master/benchmarks)
