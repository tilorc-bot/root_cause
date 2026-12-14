# 26194: Wrong result of the inverse matrix with non-commutative elements

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26194](https://github.com/sympy/sympy/issues/26194) |
| **State** | open |
| **Labels** | `NonCommutative`, `matrices` |
| **Opened** | 2024-02-08 |
| **Updated** | 2024-02-11 |

## Body

Hi, I have recently encountered an issue in calculating the inverse matrix with non-commutative elements:
```
A, C, D = sympy.symbols('A C D', commutative=False)
X = sympy.Matrix([[A, C], [C, D]])
Xinv = X.inv()

print(sympy.simplify(Xinv))
print(sympy.simplify(X*Xinv - sympy.eye(2))) # should be zero
print(sympy.simplify(Xinv*X - sympy.eye(2))) # should be zero
```
This returns
```
Matrix([[2*A*C*(2*A*C*A - A**2*C - C*A**2)**(-1) - C*A*(2*A*C*A - A**2*C - C*A**2)**(-1), -A**2*(2*A*C*A - A**2*C - C*A**2)**(-1)], [-C*(A*C - C*A)**(-1), A*(A*C - C*A)**(-1)]])
Matrix([[-1 + A*(2*A*C - C*A)*(2*A*C*A - A**2*C - C*A**2)**(-1) - C**2*(A*C - C*A)**(-1), -A**3*(2*A*C*A - A**2*C - C*A**2)**(-1) + C*A*(A*C - C*A)**(-1)], [C*(2*A*C - C*A)*(2*A*C*A - A**2*C - C*A**2)**(-1) - D*C*(A*C - C*A)**(-1), -1 - C*A**2*(2*A*C*A - A**2*C - C*A**2)**(-1) + D*A*(A*C - C*A)**(-1)]])
Matrix([[-1 - A**2*(2*A*C*A - A**2*C - C*A**2)**(-1)*C + (2*A*C - C*A)*(2*A*C*A - A**2*C - C*A**2)**(-1)*A, -A**2*(2*A*C*A - A**2*C - C*A**2)**(-1)*D + (2*A*C - C*A)*(2*A*C*A - A**2*C - C*A**2)**(-1)*C], [A*(A*C - C*A)**(-1)*C - C*(A*C - C*A)**(-1)*A, -1 + A*(A*C - C*A)**(-1)*D - C*(A*C - C*A)**(-1)*C]])
```

I think the inverse matrix in the first line of the output is wrong because it does not contain D. This is more apparent from the second and third lines, which should be `Matrix([[0, 0], [0, 0]])`.

I'm wondering if this is a bug, or maybe I'm doing something wrong?

I'm using sympy version 1.12 on python version 3.10.12.
