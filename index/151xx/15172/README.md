# 15172: Add support for configuration and auxiliary constraints in the Autolev parser

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15172](https://github.com/sympy/sympy/issues/15172) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2018-08-30 |
| **Updated** | 2019-01-31 |

## Body

This is how Autolev specifies motion constraints:
```
Dependent[1] = Dot( V_CN_N>, N1> )      
Dependent[2] = Dot( V_CN_N>, N2> )      
Constrain( Dependent[qB',qC'] )        
```
This is how the parser parses this:
```
dependent=sm.Matrix([[0]])
dependent[0] = me.dot(point_cn.vel(frame_n), frame_n.x)
dependent = dependent.row_insert(dependent.shape[0], sm.Matrix([[0]]))
dependent[dependent.shape[0]-1] = me.dot(point_cn.vel(frame_n), frame_n.y)
velocity_constraints = [i for i in dependent]
```
It then goes onto specify the dependent speeds(`qB'` and `qC'`) in the kane's method.

However, Autolev doesn't do this for configuration constraints so the parser has no way of knowing the equations and the dependent variables.

Perhaps, a made up command like `Config_Constrain()` could be added to fix this.

Adding auxiliary constraints should be more straightforward as they work similar to the dependent motion constraints.
