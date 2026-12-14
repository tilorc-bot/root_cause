# 26350: Implementing a "blacklist" in sympy.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26350](https://github.com/sympy/sympy/issues/26350) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-12 |
| **Updated** | 2024-03-21 |

## Body

Is it possible to define some sort of blacklist in sympy? Problem: I have a class, say `class Octionion(Quaternion)` which uses sympy.Quaternion. In my program I have

`u = Quaternion(2,3)*a`

where `a` an instance of Octonion. Since Quaternion has the method `__mul__(self,a)` the interpreter, maybe python, calls this method (and not `__rmul__(self,Quaternion(2,3))` with `self := a`) and the result is `SympifyError: SympifyError: octonion(a0, a1, a2, a3, a4, a5, a6, a7)`, which unfortunately seems to be not recoverable. `u = Octonion(2,3)*a` works, similarly `u = a*Quaternion(2,3)`. Here `__mul__(self,Quaternion(2,3))` with `__mul__` from Octonion is used, which automatically changes `Quaternion(2,3)` to `Octonion(2,3)`. Note that multiplication is not commutative, so that the last variant cannot be used. The same problem exists for other operators.

One idea is that a "blacklist" is implemented in Quaternion such that a call like `__mul__(self,a)` with `self = Quaternion(2,3)`  immediately returns NotImplemented with the consequence that now `__rmul__(self,Quaternion(2,3))` with `self = a` returns the correct value. Is this possible or is there a workaround? Of course `u = Octonion(Quaternion(2,3))*a` is a workaround, but this seems ugly and not really applicable, since I must know the type `Octonion, Sedenion, ...` in advance. I simply want to write `u = b*a`  in my program with `b` a Quaternion.
