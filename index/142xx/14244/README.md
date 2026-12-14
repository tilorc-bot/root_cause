# 14244: On solve(f,x), where f is the minimal polynomial of a

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14244](https://github.com/sympy/sympy/issues/14244) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-17 |
| **Updated** | 2019-02-26 |

## Body

```
>>> a = sqrt(2) + sqrt(3)
>>> f = minimal_polynomial(a, x)
>>> solve(f,x)
⎡   ___________    ___________     __________    __________⎤
⎣-╲╱ -2⋅√6 + 5 , ╲╱ -2⋅√6 + 5 , -╲╱ 2⋅√6 + 5 , ╲╱ 2⋅√6 + 5 ⎦
>>> a = sqrt(2) + 3**(Rational(1,3))
>>> f = minimal_polynomial(a, x)
>>> solve(f,x)
⎡       ⎛ 6      4      3       2              ⎞         ⎛ 6      4      3    
⎣CRootOf⎝x  - 6⋅x  - 6⋅x  + 12⋅x  - 36⋅x + 1, 0⎠, CRootOf⎝x  - 6⋅x  - 6⋅x  + 1

   2              ⎞         ⎛ 6      4      3       2              ⎞         ⎛
2⋅x  - 36⋅x + 1, 1⎠, CRootOf⎝x  - 6⋅x  - 6⋅x  + 12⋅x  - 36⋅x + 1, 2⎠, CRootOf⎝

 6      4      3       2              ⎞         ⎛ 6      4      3       2     
x  - 6⋅x  - 6⋅x  + 12⋅x  - 36⋅x + 1, 3⎠, CRootOf⎝x  - 6⋅x  - 6⋅x  + 12⋅x  - 36

         ⎞         ⎛ 6      4      3       2              ⎞⎤
⋅x + 1, 4⎠, CRootOf⎝x  - 6⋅x  - 6⋅x  + 12⋅x  - 36⋅x + 1, 5⎠⎦
```
