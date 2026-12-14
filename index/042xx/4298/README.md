# 4298: Line/Path/Curve integration --- write more tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4298](https://github.com/sympy/sympy/issues/4298) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2008-11-18 |
| **Updated** | 2019-04-24 |

## Body

bc.. There are two (tree if counting complex) types of Line integrals I:
  1) I for vector fields
  2) I for scalar fields

My ideas for I over vector field is following:
- Define the curve C (parametrized case)
  u = Function('2t+1')
  v = Function('2t-1')

C = Curve('uv', [0, 2*Pi])    # No idea if it can be done

And calculate the integral:

LineIntegrate('x + y', C)

p. Original issue for "#4298":https://github.com/sympy/sympy/issues/4298: "http://code.google.com/p/sympy/issues/detail?id=1199":http://code.google.com/p/sympy/issues/detail?id=1199

p. Original author: "https://code.google.com/u/111211129517653688844/":https://code.google.com/u/111211129517653688844/

