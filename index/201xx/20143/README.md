# 20143: type object 'BasicMeta' has no attribute 'is_NumberSymbol'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20143](https://github.com/sympy/sympy/issues/20143) |
| **State** | open |
| **Labels** | `core.numbers` |
| **Opened** | 2020-09-24 |
| **Updated** | 2020-09-29 |

## Body

I'm using sympy 1.4 to do expr sympify.
During press test, meeting an error. But the error only occur once. Error message as below.
Anyone meets this error. 
By comparing the code of sympy 1.5.1 with sympy 1.4,  code of sympy 1.5.1 is different with sympy 1.4.
Sympy1.5 first check whether "other" is Number, then do something, but 1.4 doesn't check "other" directly using it to do something.
Whethe 1.5 update the code to fix this problem?

sympy 1.4 code:
```python
    def __eq__(self, other):
        try:
            other = _sympify(other)
        except SympifyError:
            return NotImplemented
        if other.is_NumberSymbol:
            if other.is_irrational:
                return False
            return other.__eq__(self)
        if other.is_Number:
            if other.is_Rational:
                # a Rational is always in reduced form so will never be 2/4
                # so we can just check equivalence of args
                return self.p == other.p and self.q == other.q
            if other.is_Float:
```
sympy 1.5 code:
```python
    def __eq__(self, other):
        from sympy.core.power import integer_log
        try:
            other = _sympify(other)
        except SympifyError:
            return NotImplemented
        if not isinstance(other, Number):
            # S(0) == S.false is False
            # S(0) == False is True
            return False
        if not self:
            return not other
        if other.is_NumberSymbol:
            if other.is_irrational:
                return False
            return other.__eq__(self)
        if other.is_Rational:
            # a Rational is always in reduced form so will never be 2/4
            # so we can just check equivalence of args
            return self.p == other.p and self.q == other.q
        if other.is_Float:
```

Stack as:
```python
File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/decorators.py", line 91, in __sympifyit_wrapper
 return func(a, b)
 File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/decorators.py", line 129, in binary_op_wrapper
 return func(self, other)
  File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/expr.py", line 151, in __mul__
 return Mul(self, other)
 File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/cache.py", line 94, in wrapper
 retval = cfunc(*args, **kwargs)
File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/operations.py", line 31, in __new__
 args = list(map(_sympify, args))
 File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/sympify.py", line 417, in _sympify
 return sympify(a, strict=True)
 File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/sympify.py", line 268, in sympify
 if a in sympy_classes:
 File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/numbers.py", line 2081, in __eq__
 return Rational.__eq__(self, other)
 File "/usr/local/python3.7.5/lib/python3.7/site-packages/sympy/core/numbers.py", line 1726, in __eq__
 if other.is_NumberSymbol:
 AttributeError: type object 'BasicMeta' has no attribute 'is_NumberSymbol'
```
