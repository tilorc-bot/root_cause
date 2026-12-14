# 14818: Linear independency assumption

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14818](https://github.com/sympy/sympy/issues/14818) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2018-06-21 |
| **Updated** | 2019-02-09 |

## Body

Related to this [question at SO.](https://stackoverflow.com/questions/50955699/how-to-solve-equations-with-symbolic-coefficients-and-noncommutative-variables-i) 
It would be great to have a possibility to mark a set of variables as linearly independent.

For example, it will make possible to solve fully symbolic equations where `a b` cannot be expressed by means of each other:
```python
x=IndexedBase('x')
var('a b')
solve(x[0]*a + x[1]*b,[x[0],x[1]])
```
Here, the solution would be `x[0]=x[1]=0`.

Or, maybe, there is already a function to represent an element in a basis?
