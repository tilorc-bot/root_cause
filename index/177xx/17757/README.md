# 17757: Implement a printing option for sympy.physics.vector/mechanics to shorten cos,sin,tan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17757](https://github.com/sympy/sympy/issues/17757) |
| **State** | open |
| **Labels** | `physics.mechanics`, `printing` |
| **Opened** | 2019-10-19 |
| **Updated** | 2020-02-03 |

## Body

It would be nice if there was an option to `vector.init_vprinting()` that would display expressions like:

```
cos(q1)*sin(q2)+ tan(q3)
```

as

```
c1*s2+t3
```

and the latex:

```
c_1 s_2 + t_3
```

If the user uses the typical variables in Kane's books: q1, q2, ..., qn then these could display like this.
