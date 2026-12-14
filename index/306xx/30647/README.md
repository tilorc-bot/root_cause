# 30647: XOR simplification can be made on simplifed expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30647](https://github.com/sympy/sympy/issues/30647) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-02 |
| **Updated** | 2026-10-24 |

## Body

My program requires simplifed CNF/DNF expressions to be XOR-ified or XNOR-ified. Because biconditionals can be done by just inverting XOR, I don't need that.

I just really get confused at times on how to simplify certain expressions to XOR, like `(a & b & ~c) | (~a & ~b & c)`.
