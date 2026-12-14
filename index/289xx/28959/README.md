# 28959: Reshaping explanation inside explanation for matrix derivatives?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28959](https://github.com/sympy/sympy/issues/28959) |
| **State** | open |
| **Labels** | `matrices.expressions`, `tensor` |
| **Opened** | 2026-01-16 |
| **Updated** | 2026-02-08 |

## Body

I'm a bit uncertain on adding a more detailed explanation of the reshaping operator in the explanations for matrix derivatives.

Namely, adding [after this line](https://github.com/sympy/sympy/blob/30afbe52cebf2b03bab230320b9c67c9e1b96711/doc/src/explanation/modules/matrices/matrixderivatives.rst?plain=1#L222) this context:

```
To better understand the reshaping concept, let's analyze an example that demonstrates how reshaping is applied to an array of sequential numbers:

$$\left[\begin{array}{cccccccccccccccc}1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 & 13 & 14 & 15 & 16\end{array}\right]$$

Reshaping it to a $[4 \times 4]$ array results in:

$$\left[\begin{matrix}1 & 2 & 3 & 4\\5 & 6 & 7 & 8\\9 & 10 & 11 & 12\\13 & 14 & 15 & 16\end{matrix}\right]$$

Reshaping to $[2 \times 2 \times 2 \times 2]$

$$\left[\begin{matrix}\left[\begin{matrix}1 & 2\\3 & 4\end{matrix}\right] & \left[\begin{matrix}5 & 6\\7 & 8\end{matrix}\right]\\\left[\begin{matrix}9 & 10\\11 & 12\end{matrix}\right] & \left[\begin{matrix}13 & 14\\15 & 16\end{matrix}\right]\end{matrix}\right]$$

Permuting the second and third axes we get:

$$\left[\begin{matrix}\left[\begin{matrix}1 & 2\\5 & 6\end{matrix}\right] & \left[\begin{matrix}3 & 4\\7 & 8\end{matrix}\right]\\\left[\begin{matrix}9 & 10\\13 & 14\end{matrix}\right] & \left[\begin{matrix}11 & 12\\15 & 16\end{matrix}\right]\end{matrix}\right]$$

Reshaped to $[4 \times 4]$ gives:

$$\left[\begin{matrix}1 & 2 & 5 & 6\\3 & 4 & 7 & 8\\9 & 10 & 13 & 14\\11 & 12 & 15 & 16\end{matrix}\right]$$

the base array is:

$$\left[\begin{array}{cccccccccccccccc}1 & 2 & 5 & 6 & 3 & 4 & 7 & 8 & 9 & 10 & 13 & 14 & 11 & 12 & 15 & 16\end{array}\right]$$

```

Maybe it's too detailed and going a bit off topic. I'm inclined not to add this example.

Just putting this into an issue, in case anyone wants to express his opinion.

**WARNING**: do not post AI generated slop in the discussion and do not open AI generated PRs.
