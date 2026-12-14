# 20327: Finite Field coercion fails from Rational type

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20327](https://github.com/sympy/sympy/issues/20327) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-10-23 |
| **Updated** | 2020-10-25 |

## Body

Conversion from rational type to finite field should be a legal operation, by the definition of field.

```
 .../sympy/polys/domains/finitefield.py in from_sympy(self, a)
     68             return self.dtype(self.dom.dtype(int(a)))
     69         else:
---> 70             raise CoercionFailed("expected an integer, got %s" % a)
     71 
     72     def from_FF_python(K1, a, K0=None):

CoercionFailed: expected an integer, got 10159049308291039622907879161524949393526082270225/4
```
