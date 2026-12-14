# 18864: No error on dividing expression by zero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18864](https://github.com/sympy/sympy/issues/18864) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-03-14 |
| **Updated** | 2020-03-16 |

## Body

```
x = symbols('x')
plot(x/0 , (x,-10,10))
```
Expected outcome after running the the above code is `ZeroDivisionError: division by zero` . But it shows no error and got executed successfully.
```
x = symbols('x')
plot(1/0)
```
But running the above will generate the expected error. 
