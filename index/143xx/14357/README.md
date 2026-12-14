# 14357: Implement normal closure for algebraic number field extensions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14357](https://github.com/sympy/sympy/issues/14357) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-28 |
| **Updated** | 2019-02-26 |

## Body

Currently, to make normal extension you must explicitly select elements to construct the "right" primitive element.

```
In [1]: QQ.algebraic_field(root(2, 3))
Out[1]: QQ<2**(1/3)>

In [2]: _1.from_sympy(root(2, 3, 1))
...
CoercionFailed: (-1)**(2/3)*2**(1/3) is not a valid algebraic number in QQ<2**(1/3)>
In [3]: QQ.algebraic_field(root(2, 3), root(1, 3, 1))
Out[3]: QQ<2**(1/3) + (-1)**(2/3)>

In [4]: _3.from_sympy(root(2, 3, 1))
Out[4]: ANP([mpq(1,9), mpq(1,3), mpq(2,3), mpq(2,3), mpq(0,1), mpq(1,1)], [mpq(1,1), mpq(3,1), mpq(6,1), mpq(3,1), mpq(0,1), mpq(9,1), mpq(9,1)], QQ)

In [5]: _3.from_sympy(root(2, 3, 2))
Out[5]: ANP([mpq(-1,3), mpq(-2,3), mpq(-4,3), mpq(0,1), mpq(-1,1), mpq(-3,1)], [mpq(1,1), mpq(3,1), mpq(6,1), mpq(3,1), mpq(0,1), mpq(9,1), mpq(9,1)], QQ)
```


