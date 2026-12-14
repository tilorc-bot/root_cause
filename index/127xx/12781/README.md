# 12781: Indexed docs should be clearer about how code printers handle it

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12781](https://github.com/sympy/sympy/issues/12781) |
| **State** | open |
| **Labels** | `Documentation`, `codegen` |
| **Opened** | 2017-06-21 |
| **Updated** | 2018-07-08 |

## Body

```py
>>> n = symbols('n', integer=True)
>>> from sympy.codegen.ast import Assignment
>>> ccode(Assignment(Indexed("A", Idx('i', (0, n))), 0))
'for (int i=0; i<n + 1; i++){\n   A[i] = 0;\n}'
>>> fcode(Assignment(Indexed("A", Idx('i', (0, n))), 0))
'      do i = 1, n + 1\n         A(i) = 0\n      end do'
```

The C loop runs from `[0, n]`, the Fortran loop runs from `[1, n+1]`, that is, it increased the index by one. 

So two things here should be documented:

- The upper limit is included (unlike what you might expect with ranges). This makes sense since you can also use `Idx` in `summation`, but it should be documented better.
- In 1-indexing languages such as Fortran or Julia, the loop indices are increased by one.
