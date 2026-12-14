# 26950: Unexpected result when `.diff`-ing function with `MatrixSymbol`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26950](https://github.com/sympy/sympy/issues/26950) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2024-08-11 |
| **Updated** | 2024-08-12 |

## Body

I would simply like to define a symbolic function of this signature

f: ℝ^𝑑 → ℝ

and obtain the gradient symbolically. The function does not have any concrete definition. What I am expecting is some symbolic expression like '∇f(𝑥)'.

When I try this in `sympy`, it gives me zero !

![image](https://github.com/user-attachments/assets/0e788518-f8b1-43cc-b247-455318c08f59)

Can anyone explain why ?
