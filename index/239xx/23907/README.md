# 23907: pure text simpler utility for tables than TableForm

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23907](https://github.com/sympy/sympy/issues/23907) |
| **State** | open |
| **Labels** | `utilities` |
| **Opened** | 2022-08-10 |
| **Updated** | 2022-08-10 |

## Body

I wonder if a simpler text-table utility might be useful. TableForm might be more complicated than needed for some situations.
```python
def titled_table(t, align="<^|>"):
    """print lines of a table, justified under headings
    given by the first row with two spaces between columns and
    each column as wide as necessary; alignment is left ('<')
    center ('^' or '|'), or right ('>').

    Examples
    ========

    >>> dat = [list('abc'), ['this', 'was', 'all of them']]
    >>> titled_table(dat, "<")
    a     b    c
    ----  ---  -----------
    this  was  all of them
    >>> titled_table(dat, "|")
     a     b        c
    ----  ---  -----------
    this  was  all of them
    >>> titled_table(dat, ">")
       a    b            c
    ----  ---  -----------
    this  was  all of them
    """
    assert align and align[0] in '<|^>'
    h = align[0]
    if h == "<":
        how = lambda s, i: s.ljust(i)
    elif h in "|^":
        how = lambda s, i: s.center(i)
    else:
        how = lambda s, i: s.rjust(i)
    long = [0]*len(t[0])
    for r in t:
        for i, ri in enumerate(r):
            long[i] = max(long[i], len(ri))
    t.insert(1,['-'*l for l in long])
    for r in t:
        for i, ri in enumerate(r):
            eol = '  ' if i != len(r) - 1 else None
            print(how(ri, long[i]), end=eol)
```
Or maybe an option to leave blanks between columns (like shown in the docstring of this function) would be sufficient.
