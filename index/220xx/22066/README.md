# 22066: simplification of the conditions for relationals (i.e. Piecewise)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22066](https://github.com/sympy/sympy/issues/22066) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise` |
| **Opened** | 2021-09-10 |
| **Updated** | 2022-06-26 |

## Body

The following expression
```python
import sympy as sy

x   = sy.symbols("x")
L   = sy.symbols("L", nonzero = True)
k, l = sy.symbols("k, l",   integer=True, nonnegative = True )

integral = sy.Integral( sy.cos( (x*k*sy.pi) / L) * sy.cos( (x*l*sy.pi) / L), (x, -L, L) )
eq = sy.Eq( integral , sy.simplify(integral.doit()) )
eq
```
results in

![image](https://user-images.githubusercontent.com/38977579/132847655-4b07e791-09ca-4291-b7e2-cc2d7db4fcec.png)

Based on the assumptions given for the symbols the conditions stated in the cases statement are not as expected.
The solution I expected is 
 
![image](https://user-images.githubusercontent.com/38977579/132848017-41c7940d-9a4b-4395-b698-5815b67fb552.png)

There are two things that are bothering me

1. cases statement 0 and 1 are conflictive
2. k = -l is always a false statement as k and l where defined as non negative integers

Is there something I'm missing or is this a bug?

