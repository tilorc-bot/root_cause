# 11798: buggy count_ops ?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11798](https://github.com/sympy/sympy/issues/11798) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2016-11-02 |
| **Updated** | 2019-03-13 |

## Body

I'm sorry I couldn't reproduce this with a simpler test case. However...

I have this expression:

```
In [0]: b
Out[62]: 0.0025*(5.70469135802469*(u[t - 1, x, y, z - 1] + u[t - 1, x, y, z + 1] + u[t - 1, x, y - 1, z] + u[t - 1, x, y + 1, z] + u[t - 1, x - 1, y, z] + u[t - 1, x + 1, y, z]) + 675.555555555556*damp[x, y, z]*u[t - 2, x, y, z] - 800.0*m[x, y, z]*u[t - 2, x, y, z] + 1600.0*m[x, y, z]*u[t - 1, x, y, z] - 34.2281481481482*u[t - 1, x, y, z])/(1.68888888888889*damp[x, y, z] + 2*m[x, y, z])
```
which comprises 3 args:
```
In [1]: b.args
Out[1]:
(0.00250000000000000,
 1/(1.68888888888889*damp[x, y, z] + 2*m[x, y, z]),
 5.70469135802469*(u[t - 1, x, y, z - 1] + u[t - 1, x, y, z + 1] + u[t - 1, x, y - 1, z] + u[t - 1, x, y + 1, z] + u[t - 1, x - 1, y, z] + u[t - 1, x + 1, y, z]) + 675.555555555556*damp[x, y, z]*u[t - 2, x, y, z] - 800.0*m[x, y, z]*u[t - 2, x, y, z] + 1600.0*m[x, y, z]*u[t - 1, x, y, z] - 34.2281481481482*u[t - 1, x, y, z])
```

But I get the following:

```
In [2]: count_ops(b, visual=True)
Out[2]: 11*ADD + DIV + 15*MUL + 15*SUB

In [3]: count_ops(b.args, visual=True)
Out[3]: 11*ADD + DIV + 10*MUL + 15*SUB
```
By visually inspecting ``b``, I count 11 Muls, while ``count_ops`` says there are 15. If I apply ``count_ops`` to ``b``'s arguments, I get a more reasonable number.

I apologise in advance if this is a known issue (I couldn't find a similar thread) or if it's actually *not* an issue and I'm missing something stupid. 
