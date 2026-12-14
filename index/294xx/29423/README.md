# 29423: Support thousands separator/digit grouping in LaTeX printer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29423](https://github.com/sympy/sympy/issues/29423) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-03-16 |
| **Updated** | 2026-03-20 |

## Body

I wish to support using a (thin) space to separate thousands (in an educational context) when printed as TeX. This should be the primary functionality of a digit grouping feature, as it is an [international standard](https://metricviews.uk/2023/07/07/space-dilemmas-for-writing-metric-symbols-and-thousands-separators/).
More advanced patterns could be supported at some point, but my request concerns a minimal implementation. See https://en.wikipedia.org/wiki/Decimal_separator#Digit_grouping for all details
