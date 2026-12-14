# 24791: Solving ab + c = 2020 a + bc = 2021, for integers a,b,c doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24791](https://github.com/sympy/sympy/issues/24791) |
| **State** | open |
| **Labels** | `solvers`, `solvers.diophantine`, `solvers.solve` |
| **Opened** | 2023-02-25 |
| **Updated** | 2023-02-25 |

## Body

```python
>>> a,b,c = symbols('a b c', integer=True)
>>> eq1 = Eq(a*b + c, 2020)
>>> eq2 = Eq(a + b*c, 2021)
>>> solve((eq1, eq2), (a, b, c))
```

gives
```
⎡⎛    ⎛     _________________________       ⎞              _________________________
⎢⎜    ⎜    ╱    2                           ⎟             ╱    2
⎢⎜    ⎜  ╲╱  4⋅c  - 8080⋅c + 4084441    2021⎟           ╲╱  4⋅c  - 8080⋅c + 4084441
⎢⎜- c⋅⎜- ──────────────────────────── + ────⎟ + 2021, - ──────────────────────────── +
⎣⎝    ⎝              2⋅c                2⋅c ⎠                       2⋅c

       ⎞  ⎛    ⎛   _________________________       ⎞            _______________________
       ⎟  ⎜    ⎜  ╱    2                           ⎟           ╱    2
2021   ⎟  ⎜    ⎜╲╱  4⋅c  - 8080⋅c + 4084441    2021⎟         ╲╱  4⋅c  - 8080⋅c + 408444
────, c⎟, ⎜- c⋅⎜──────────────────────────── + ────⎟ + 2021, ──────────────────────────
2⋅c    ⎠  ⎝    ⎝            2⋅c                2⋅c ⎠                     2⋅c

__          ⎞⎤
            ⎟⎥
1    2021   ⎟⎥
── + ────, c⎟⎥
     2⋅c    ⎠⎦
```

Instead of something like `{{a -> 673, b -> 2, c -> 674}, {a -> 2021, b -> 0, c -> 2020}}` like Mathematica gives
