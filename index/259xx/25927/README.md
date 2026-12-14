# 25927: Quaternion to_euler returns different values depending on angle_addition label:algebras

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25927](https://github.com/sympy/sympy/issues/25927) |
| **State** | open |
| **Labels** | `algebras` |
| **Opened** | 2023-11-26 |
| **Updated** | 2025-08-14 |

## Body

In a toy example using a quaternion to represent a frame rotating around the x-axis, Quaternion.to_euler('zyx') returns different results depending on the setting angle_addition. As a reference the result of rotating the vector [0,0,1] is plotted as well:

![image](https://github.com/sympy/sympy/assets/10725395/39af0606-fcf5-454f-9f8e-debd5aba44e4)

The angle range of the result seems to be incorrect for the angle_addition=True case as well.

Thanks for looking into this, I really appreciate the library!
