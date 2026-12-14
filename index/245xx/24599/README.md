# 24599: floor/ceiling of odd or even number divided by 2 could be simpler

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24599](https://github.com/sympy/sympy/issues/24599) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2023-01-26 |
| **Updated** | 2023-01-26 |

## Body

An issue raised on [SO](https://stackoverflow.com/questions/75236716/anyway-to-get-rid-of-math-floor-for-positive-odd-integers-with-sympy-simplify/75241386#75241386) brings up the question of whether the simple case of `odd` divided by 2 should automatically return the equivalent non-function form of the expression, `(odd - 1)/2` just like `floor(even/2)` automatically becomes `even/2`.

Also, the expression `(odd+/-1)/2` should be recognized as an integer since `odd +/- 1` is recognized as even and `even/2` is recognized as being an integer:
```python
>>> o, e = Dummy(odd=True), Dummy(even=True)
>>> (e/2).is_integer
True
>>> (o+1).is_even
True
>>> ((o+1)/2).is_integer
```
