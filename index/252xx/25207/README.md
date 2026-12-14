# 25207: TypeError simplifying Contains 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25207](https://github.com/sympy/sympy/issues/25207) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-06-06 |
| **Updated** | 2023-06-06 |

## Body

Calling `simplify` on a `Contains(element, set)` seems to throw a `TypeError` if the element contains a free symbol.

A workaround is to use `as_relational`, though personally I prefer the 'contains' syntax.

```python
import sympy

a = sympy.Interval(0, 1) \
    .as_relational(sympy.Symbol('x')/2)

b = sympy.Contains(
    sympy.Symbol('x')/2,
    sympy.Interval(0, 1)
)

print(a)
print(sympy.simplify(a))
print(b)
print(sympy.simplify(b))
```

```
(0 <= x/2) & (x/2 <= 1)
(x >= 0) & (x <= 2)
Contains(x/2, Interval(0, 1))

-------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
```
<details><summary>Traceback</summary>
<pre>
Cell In[11], line 15
     13 print(sympy.simplify(a))
     14 print(b)
---> 15 print(sympy.simplify(b))

File ~/.local/lib/python3.11/site-packages/sympy/simplify/simplify.py:601, in simplify(expr, ratio, measure, rational, inverse, doit, **kwargs)
    599 _eval_simplify = getattr(expr, '_eval_simplify', None)
    600 if _eval_simplify is not None:
--> 601     return _eval_simplify(**kwargs)
    603 original_expr = expr = collect_abs(signsimp(expr))
    605 if not isinstance(expr, Basic) or not expr.args:  # XXX: temporary hack

File ~/.local/lib/python3.11/site-packages/sympy/logic/boolalg.py:475, in BooleanFunction._eval_simplify(self, **kwargs)
    473     return rv.simplify(**kwargs)
    474 rv = rv.func(*[a.simplify(**kwargs) for a in rv.args])
--> 475 return simplify_logic(rv)

File ~/.local/lib/python3.11/site-packages/sympy/logic/boolalg.py:2874, in simplify_logic(expr, form, deep, force, dontcare)
   2872 # standardize constants to be 1 or 0 in keeping with truthtable
   2873 c = [1 if i == True else 0 for i in c]
-> 2874 truthtable = _get_truthtable(v, expr, c)
   2875 if dontcare is not None:
   2876     dctruthtable = _get_truthtable(v, dontcare, c)

File ~/.local/lib/python3.11/site-packages/sympy/logic/boolalg.py:2897, in _get_truthtable(variables, expr, const)
   2895         return _get_tt(tab)
   2896     return inputs
-> 2897 res = [const + k[1] for k in _get_tt([[expr, []]]) if k[0]]
   2898 if res == [[]]:
   2899     return []

File ~/.local/lib/python3.11/site-packages/sympy/logic/boolalg.py:2893, in _get_truthtable.._get_tt(inputs)
   2891 if _variables:
   2892     v = _variables.pop()
-> 2893     tab = [[i[0].xreplace({v: false}), [0] + i[1]] for i in inputs if i[0] is not false]
   2894     tab.extend([[i[0].xreplace({v: true}), [1] + i[1]] for i in inputs if i[0] is not false])
   2895     return _get_tt(tab)

File ~/.local/lib/python3.11/site-packages/sympy/logic/boolalg.py:2893, in (.0)
   2891 if _variables:
   2892     v = _variables.pop()
-> 2893     tab = [[i[0].xreplace({v: false}), [0] + i[1]] for i in inputs if i[0] is not false]
   2894     tab.extend([[i[0].xreplace({v: true}), [1] + i[1]] for i in inputs if i[0] is not false])
   2895     return _get_tt(tab)

File ~/.local/lib/python3.11/site-packages/sympy/core/basic.py:1230, in Basic.xreplace(self, rule)
   1168 def xreplace(self, rule):
   1169     """
   1170     Replace occurrences of objects within the expression.
   1171 
   (...)
   1228 
   1229     """
-> 1230     value, _ = self._xreplace(rule)
   1231     return value

File ~/.local/lib/python3.11/site-packages/sympy/core/basic.py:1252, in Basic._xreplace(self, rule)
   1250     args = tuple(args)
   1251     if changed:
-> 1252         return self.func(*args), True
   1253 return self, False

File ~/.local/lib/python3.11/site-packages/sympy/core/cache.py:72, in __cacheit..func_wrapper..wrapper(*args, **kwargs)
     69 @wraps(func)
     70 def wrapper(*args, **kwargs):
     71     try:
---> 72         retval = cfunc(*args, **kwargs)
     73     except TypeError as e:
     74         if not e.args or not e.args[0].startswith('unhashable type:'):

File ~/.local/lib/python3.11/site-packages/sympy/core/function.py:307, in Application.__new__(cls, *args, **options)
    304     raise ValueError("Unknown options: %s" % options)
    306 if evaluate:
--> 307     evaluated = cls.eval(*args)
    308     if evaluated is not None:
    309         return evaluated

File ~/.local/lib/python3.11/site-packages/sympy/sets/contains.py:33, in Contains.eval(cls, x, s)
     29 @classmethod
     30 def eval(cls, x, s):
     32     if not isinstance(s, Set):
---> 33         raise TypeError('expecting Set, not %s' % func_name(s))
     35     ret = s.contains(x)
     36     if not isinstance(ret, Contains) and (
     37             ret in (S.true, S.false) or isinstance(ret, Set)):

TypeError: expecting Set, not BooleanFalse
</pre>
</details> 

