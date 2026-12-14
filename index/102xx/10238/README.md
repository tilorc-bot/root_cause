# 10238: cse doesn't handle noncommutatives

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10238](https://github.com/sympy/sympy/issues/10238) |
| **State** | open |
| **Labels** | `NonCommutative`, `simplify` |
| **Opened** | 2015-12-11 |
| **Updated** | 2020-07-16 |

## Body

```
In [5]: var("A B C D E", commutative=False)
Out[5]: (A, B, C, D, E)

In [6]: cse([A*B*A*B*C*D, A*A*B*E*C*D])
Out[6]:
⎛    ⎡              2        ⎤⎞
⎝[], ⎣A⋅B⋅A⋅B⋅C⋅D, A ⋅B⋅E⋅C⋅D⎦⎠
```

I plan on fixing this, but I'm trying to figure out the algorithm. Any suggestions are welcome. 

