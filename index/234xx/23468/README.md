# 23468: experimental_lambdify.py:188: UserWarning: The evaluation of the expression is problematic.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23468](https://github.com/sympy/sympy/issues/23468) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2022-05-06 |
| **Updated** | 2024-04-09 |

## Body

Hi,

I encountered a message asking me to "Please report this as a bug", so here it is:

```
>>> z = symbols('z')
>>> X1 = Normal('x1', 2, 1)
>>> X2 = Normal('x2', 1, .5)
>>> Z = X1*X2
>>> Z_pdf = density(Z, evaluate=False)(z).simplify()
>>> Z_pdf
<see image_Z_pdf>
>>> Z_pdf.subs({z:1}).evalf()
0.289745202210152
>>> Z_pdf.subs({z:2}).evalf()
0.26043713576498
>>> plot(Z_pdf, (z,1,2))
.../lib/python3.8/site-packages/sympy/plotting/experimental_lambdify.py:188: 
UserWarning: The evaluation of the expression is problematic.
We are trying a failback method that may still work. 
Please report this as a bug.
  return self.__call__(args)
```

image_Z_pdf:
<img width="261" alt="image" src="https://user-images.githubusercontent.com/21223025/167054169-5d9a004a-731d-45f9-b6d9-b145ec6bfc28.png">

Environment:
> Sympy: 1.10.1
> Python: 3.8.10
> macOS: 11.6.5

Thank you.
