# 16713: collect() could provide sensible behavior when collecting a non-commutative symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16713](https://github.com/sympy/sympy/issues/16713) |
| **State** | open |
| **Labels** | `NonCommutative`, `simplify` |
| **Opened** | 2019-04-23 |
| **Updated** | 2024-05-22 |

## Body

The background is #15447 fixed #14608 by raising exception when collecting a non-commutative symbol. This is also related to an old open issue #3741 .

Simply rejecting all `collect` call that includes non-commutative symbols is not ideal. `collect` is not well defined for all scenarios but for some cases it could provide sensible behavior:

## The trivial case

```python
>>> a, b = symbols('a b', commutative=False)
>>> collect(a*b, a)
a*b
```

## The well-ordered case

```python
>>> collect(a*b + 2*a*b, b)
3*a*b
```

## The order-preserving case

```python
>>> collect(a*b + 2*a*b + b*a + b*3*a, b)
3*a*b+b*4*a
```

## The anti-commutative case

SymPy doesn't support such constraint yet, but let's imagine that it looks like this:

```python
>>> a, b = symbols('a b', commutative=False, anti_commutative=True)
>>> collect(a*b - b*a, a)
2*a*b
```

This case is only for demonstration and probably not feasible to implement in SymPy.

## Motivation 

[pygae/galgebra](https://github.com/pygae/galgebra/) is now broken under SymPy 1.4 mainly due to #15447 . It used `collect()` in the scenarios described above for Geometric Product which is non-commutative in general and anti-commutative or even commutative when certain conditions are met: namely, `ab` can be broken into commutative part and anti-commutative part and one part could vanish under certain conditions.

BTW Commutative or not is actually a property of the algebra and not the symbols themselves.

The tracking issue in pygae/galgebra is pygae/galgebra#31 .

