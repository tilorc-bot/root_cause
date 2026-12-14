# 2962: Issues substituting matrices into an expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2962](https://github.com/sympy/sympy/issues/2962) |
| **State** | open |
| **Labels** | `Needs Decision`, `NonCommutative`, `core`, `matrices`, `matrices.expressions` |
| **Opened** | 2014-02-24 |
| **Updated** | 2019-04-28 |

## Body

I had a few issues substituting matrices into an expression. 

First, I just tried using non-commutative symbols. This fails miserably:

``` pytb
>>> x, y = symbols('x y', commutative=False)
>>> expr = x*y
>>> expr.subs({x: Matrix([[1, 1], [0, 1]]), y: Matrix([[0, 1], [1, 0]])})
Traceback (most recent call last):
  File "<ipython-input-9-291a18405d77>", line 1, in <module>
    expr.subs({x: Matrix([[1, 1], [0, 1]]), y: Matrix([[0, 1], [1, 0]])})
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/basic.py", line 976, in subs
    rv = rv._subs(old, new, **kwargs)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/cache.py", line 93, in wrapper
    r = func(*args, **kw_args)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/basic.py", line 1090, in _subs
    rv = fallback(self, old, new)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/basic.py", line 1067, in fallback
    rv = self.func(*args)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/cache.py", line 93, in wrapper
    r = func(*args, **kw_args)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/operations.py", line 40, in __new__
    c_part, nc_part, order_symbols = cls.flatten(args)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/mul.py", line 336, in flatten
    b1, e1 = o1.as_base_exp()
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/matrices/matrices.py", line 3039, in __getattr__
    "%s has no attribute %s." % (self.__class__.__name__, attr))
AttributeError: ImmutableMatrix has no attribute as_base_exp.
```

Then I tried using matrix symbols. If you use symbolic shape, it doesn't work (not too surprising):

``` pytb
>>> n, m = symbols('n m', integer=True)
>>> x = MatrixSymbol('x', n, m)
>>> y = MatrixSymbol('y', m, n)
>>>
>>> x*y
x*y
>>> expr = x*y
>>> expr.subs({x: Matrix([[1, 1], [0, 1]]), y: Matrix([[0, 1], [1, 0]])})
Traceback (most recent call last):
  File "<ipython-input-15-291a18405d77>", line 1, in <module>
    expr.subs({x: Matrix([[1, 1], [0, 1]]), y: Matrix([[0, 1], [1, 0]])})
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/basic.py", line 976, in subs
    rv = rv._subs(old, new, **kwargs)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/cache.py", line 93, in wrapper
    r = func(*args, **kw_args)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/basic.py", line 1090, in _subs
    rv = fallback(self, old, new)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/core/basic.py", line 1067, in fallback
    rv = self.func(*args)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/matrices/expressions/matmul.py", line 35, in __new__
    validate(*matrices)
  File "/Users/aaronmeurer/Documents/python/sympy/sympy/sympy/matrices/expressions/matmul.py", line 117, in validate
    raise ShapeError("Matrices %s and %s are not aligned"%(A, B))
ShapeError: Matrices Matrix([
[1, 1],
[0, 1]]) and y are not aligned
```

It does work if you use `xreplace`, because that replaces the symbols all at once (why doesn't subs do this?).

``` py
>>> expr.xreplace({x: Matrix([[1, 1], [0, 1]]), y: Matrix([[0, 1], [1, 0]])})
Matrix([
[1, 1],
[0, 1]])*Matrix([
[0, 1],
[1, 0]])
```

But then there is no way to evaluate it

``` py
>>> expr.xreplace({x: Matrix([[1, 1], [0, 1]]), y: Matrix([[0, 1], [1, 0]])}).doit()
Matrix([
[1, 1],
[0, 1]])*Matrix([
[0, 1],
[1, 0]])
```

If I set the shape to what it's supposed to be, subs works:

``` py
>>> expr.subs({x: Matrix([[1, 1], [0, 1]]), y: Matrix([[0, 1], [1, 0]])})
Matrix([
[1, 1],
[0, 1]])*Matrix([
[0, 1],
[1, 0]])
```

but again, how do I actually evaluate the dang thing?

``` py
>>> expr.subs({x: Matrix([[1, 1], [0, 1]]), y: Matrix([[0, 1], [1, 0]])}).doit()
Matrix([
[1, 1],
[0, 1]])*Matrix([
[0, 1],
[1, 0]])
```

So there are a few issues here, and probably some of what I did above shouldn't actually work. But I think at least the very last one should (in particular, `doit` should work).

@mrocklin 

