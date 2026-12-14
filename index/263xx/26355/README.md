# 26355: Adding NotImplemented to standard operators in Quaternion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26355](https://github.com/sympy/sympy/issues/26355) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-13 |
| **Updated** | 2024-03-19 |

## Body

I think it's possible to change `Quaternion.__add__(self,other)` in class `sympy.Quaternion` (and other operators like `add`) without changing the actual code of `sympy.Quaternion` in any essential way by introducing a Blacklist with
`Blacklist = []`
in class definion of Quaternion and then to replace f.i.
```
def __add__(self,other):
    return add.self(other)
```
by
```
 def __add__(self,other):
    if type(other) in Blacklist:
        return NotImplemented
    else:
        return self.add(other)
```
Similarly for the other operators. This would allow constructs like `a+b` with Quaternion `a` and `b` of a type unknown to Quaternion. With a construct like above actually `a+b` would be resolved as `self.__radd__(a)` with `self = b`. `__radd__ then can handle internally `a+b`. Without replacement the interpreter does not know what to do. See also my [issue](https://github.com/sympy/sympy/issues/26350)

