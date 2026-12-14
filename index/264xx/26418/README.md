# 26418: Xor simplifications to Handle Negations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26418](https://github.com/sympy/sympy/issues/26418) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-29 |
| **Updated** | 2024-04-01 |

## Body



## Description:
 Currently, Xor is limited to canceling out duplicates but does not handle negations.

## Changes Proposed:

Modify Xor._eval_simplify to call super()._eval_simplify.
Extend Xor to handle canceling out negations in expressions like Xor(b^~b).

## Rationale:

This change aligns Xor with And and Or in terms of simplification behavior, ensuring consistency across logical operations.
By enabling Xor to handle negations, we enhance its functionality and make it more versatile for users.
The proposed changes adhere to the goal of minimizing automatic evaluation, as excessive automatic simplification can lead to performance issues and limit the representation of certain expressions, as discussed in the SymPy documentation.


