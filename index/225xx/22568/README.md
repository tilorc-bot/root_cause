# 22568: Max and Min of sets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22568](https://github.com/sympy/sympy/issues/22568) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2021-11-30 |
| **Updated** | 2021-11-30 |

## Body

It seems like the support for `Max` and `Min` over sets in very limited.

```
In [51]: Max(Range(5))
Traceback (most recent call last):

  File "C:\Users\Oscar\AppData\Local\Temp/ipykernel_3492/1594959331.py", line 1, in <module>
    Max(Range(5))

  File "C:\Users\Oscar\sympy\sympy\functions\elementary\miscellaneous.py", line 393, in __new__
    args = frozenset(cls._new_args_filter(args))

  File "C:\Users\Oscar\sympy\sympy\functions\elementary\miscellaneous.py", line 566, in _new_args_filter
    raise ValueError("The argument '%s' is not comparable." % arg)

ValueError: The argument 'Range(0, 5, 1)' is not comparable.
```

It may make sense to use `.sup` and `.inf` in case of sets, which will introduce at least basic support for `Range` and maybe some other sets. 

(In reality, I want to write an expression for `Max` of an `ImageSet` and substitute constants to evaluate it.)
