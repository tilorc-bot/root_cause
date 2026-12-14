# 15012: Piecewise with nan gives invalid Octave/Matlab code

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15012](https://github.com/sympy/sympy/issues/15012) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-08-02 |
| **Updated** | 2018-08-30 |

## Body

Consider
```
>>> f = Piecewise((42, x>7), (nan, True))
>>> f
⎧42   for x > 7
⎨              
⎩nan  otherwise
>>> octave_code(f)
'((x > 7).*(42) + (~(x > 7)).*(NaN))'
```
But this is wrong for `x = 8` because `nan*0` is `nan` rather than `0`.  Should make sure the other codegen don't have a similar problem.

Could perhaps be fixed by checking if any of the subfunctions of the `Piecewise` are `nan` and if so, printing the code differently: it may not be possible to do it with inline code.

- - - -

This is probably "easy to fix" if:
   * you're familiar with Octave or Matlab.
   * you understand the difference between `*` and `.*`.

