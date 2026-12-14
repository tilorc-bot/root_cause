# 26700: Simplification of equations with Singularity Functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26700](https://github.com/sympy/sympy/issues/26700) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2024-06-13 |
| **Updated** | 2024-06-26 |

## Body

The SymPy code is currently not able to simplify equations with singularity functions. This does not lead to incorrect results, but it can give result with weird notation. An example where this happens is shown in #26683. @Tom-van-Woudenberg shows [this](https://github.com/Tom-van-Woudenberg/Macaulay-various/blob/main/example_julia_3.ipynb) file where the outputs from calculations in the Beam module look a bit weird. The equations with singularity functions can be still be simplified. 

The simplification of equations with singularity functions does not happen right now. This is shown in the following example: 
``` 
x = Symbol('x')
a = SingularityFunction(x, 0, 0)
a**2
```
Output: $(< x > ^0)^2$
This can be simplified to: $< x > ^0$

Another example:
```
x = Symbol('x')
a = SingularityFunction(x, 0, 0)
b = SingularityFunction(x, 0, 1)
a * b
````
Output: $< x > ^0 < x > ^1$
This can be simplified to: $< x > ^1$


This is obviously not a pressing issue. Still, it would be better if these equations with singularity functions would be automatically simplified. This would make the equations shorter and easier to understand. 

