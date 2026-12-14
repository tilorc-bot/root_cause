# 26818: ArraySymbol with Addition (+) behaves unexpectedly when not indexed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26818](https://github.com/sympy/sympy/issues/26818) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-07-15 |
| **Updated** | 2024-07-15 |

## Body

Addition involving unindexed Symbols produces unexpected results, e.g one can not add an ArraySymbol with a concrete Array and one can add Arrays of different shapes

```python

In [1]: from sympy import Array

In [2]: from sympy.abc import i

In [3]: from sympy.tensor.array.expressions import ArraySymbol

In [4]: A = ArraySymbol('A', (3, ))

In [5]: A + Array([1,2,3])
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[5], line 1
----> 1 A + Array([1,2,3])

TypeError: unsupported operand type(s) for +: 'ArraySymbol' and 'ImmutableDenseNDimArray'

In [6]: C = ArraySymbol('C', (3,3))

In [7]: A + C. # Should fail because A and C have different shapes
Out[7]: A + C

In [8]: A[i] + Array([1,2,3])[i]
Out[8]: A[i] + [1, 2, 3][I]
```

Even when indexing the behavior seems unexpected - adding ```A``` and ```B``` with an index produces an ```Add``` object as opposed to an ```ArrayAdd``` and therefore doesn't provide an ```.as_explicit()``` method.  Utilizing ```convert_indexed_to_array``` produces the expected behavior.

```python
In [9]: from sympy.tensor.array.expressions import convert_indexed_to_array

In [10]: B = ArraySymbol('B', (3, ))

In [11]: A[i] + B[i]
Out[11]: A[i] + B[i]

In [12]: type(A[i] + B[i])
Out[12]: sympy.core.add.Add

In [13]: convert_indexed_to_array(A[i] + B[i]).as_explicit()
Out[13]: [A[0] + B[0], A[1] + B[1], A[2] + B[2]]
```


