# 27473: Inconsistent secondquant behaviour

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27473](https://github.com/sympy/sympy/issues/27473) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-01-13 |
| **Updated** | 2025-01-26 |

## Body

`AnnihilateFermion(1).apply_operator(FockStateFermionKet((1,2)))`
evaluates, correctly, to |(2,)>
But
`(AnnihilateFermion(b)*FockStateFermionKet((1,2))).subs(b,1)`
evaluates to `a_1 |(1,2)>`, meaning the action of the operator is not performed. 
While:
`AnnihilateFermion(b).apply_operator(FockStateFermionKet((1,2)))`
evaluates to 0.
What is the correct way of specifying applying symbolic creation/annihilation operators on Fock states?
