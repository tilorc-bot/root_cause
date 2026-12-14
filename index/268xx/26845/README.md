# 26845: sympy.vector.gradient is not working properly if the expression has pow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26845](https://github.com/sympy/sympy/issues/26845) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2024-07-21 |
| **Updated** | 2024-07-21 |

## Body

When the expression contains a power operation, the gradient function seems to not perform optimally. In fact, it provides incorrect results. This discrepancy becomes evident when I derive each component individually and compare these results with those from the diff function. For instance, if the denominator of a scalar quantity contains a square root that includes several variables from various coordinate systems, the calculation of the gradient becomes unsuccessful. To put it in more specific terms, when you perform a cross product operation on two vectors and subsequently normalize the result to obtain a unit vector, and then carry out a dot product operation with another vector, you end up with a scalar. The expression for normalization in the denominator of this scalar incorporates variables from multiple coordinate systems. This complex scenario can lead to difficulties in computations with gradients.

For instance, the following expression may yield an incorrect component of the partial derivative with respect to x_a when utilizing the gradient function.
![image](https://github.com/user-attachments/assets/9c2f9e7e-59e1-4f6f-a908-5a20fd4fa303)

For reference I provided a text expression:
((a.x - d.x)*((a.y - b.y)*(a.z - c.z) - (a.y - c.y)*(a.z - b.z)) - (a.y - d.y)*((a.x - b.x)*(a.z - c.z) - (a.x - c.x)*(a.z - b.z)) + (a.z - d.z)*((a.x - b.x)*(a.y - c.y) - (a.x - c.x)*(a.y - b.y)))/sqrt(((a.x - b.x)*(a.y - c.y) - (a.x - c.x)*(a.y - b.y))**2 + ((a.x - b.x)*(a.z - c.z) - (a.x - c.x)*(a.z - b.z))**2 + ((a.y - b.y)*(a.z - c.z) - (a.y - c.y)*(a.z - b.z))**2)



