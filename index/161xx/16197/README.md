# 16197: allow matrix shape to be specified by size

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16197](https://github.com/sympy/sympy/issues/16197) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-03-07 |
| **Updated** | 2019-03-16 |

## Body

Initially this issue suggested honoring a new keyword `size`. Instead of that perhaps matrices could just default to square if only one of rows or cols is specified. For things that must be square (eye) we have that behavior; `ones` and `randMatrix` also allow only a single argument.

```python
def get_shape(**kwargs):
    """Return tuple (rows, cols) which will be (None, None) or contain
    nonnegative integer values for rows and cols, defaulting to square if
    only one of the values is give, e.g. `get_shape(rows=3) -> (3, 3)`
    """
    rows = kwargs.get('rows', None)
    cols = kwargs.get('cols', None)
    if rows is None:
        (rows, cols) = (cols, rows)
    cols = (rows if cols is None else cols)
    if rows is not None:
        size = (rows, cols) = map(as_int, (rows, cols))
        if any(i < 0 for i in size):
            raise ValueError('matrix dimensions cannot be negative')
```

I would suggest not starting this as a PR unless there is positive feedback here from members familiar with Matrix codebase.
