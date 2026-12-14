# 18837: Enhancing consistency for evaluate and doit

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18837](https://github.com/sympy/sympy/issues/18837) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-03-12 |
| **Updated** | 2022-06-09 |

## Body

This issue is related to:  
- Issues #17280, #18764, #18787 
- PRs #18826, #18829

and possibly more.

# Issues

There are many 'evaluatable' classes across sympy, e.g. `Add`, `MatAdd`, `Derivative`, `Subs`, etc.  
The main concept is that `.doit()` method evaluates these, but there are heavy inconsistencies among them.

__1. `evaluate` option__
---
Some classes take `evaluate` option, which evaluates the result.
```python
>>> Add(x, x, evaluate=True)
2*x
>>> Add(x, x, evaluate=False)
x + x
>>> Derivative(x, x, evaluate=False)
Derivative(x, x)
>>> Derivative(x, x, evaluate=True)
1
```
Some classes do not:
```python
>>> Subs(x, x,1, evaluate=True) # expect 1
Subs(x, x, 1)
```

[And some default to the global setting for `evaluate` while others (like `Piecewise`) do not.]

__2. `.doit(deep=False)` method__
---
Some classes return evaluated result by `doit(deep=False)`.
```python
>>> Derivative(x,x).doit(deep=False)
1
```
Some classes do not:
```python
>>> Add(x, x, evaluate=False).doit(deep=False) # expect 2*x
x + x
```

__3. Evaluation using operator__
---
Matrices always return evaluated result when operator method (e.g. `__add__`) are used.
```python
>>> A = MatrixSymbol('A', 2,2)
>>> MatAdd(A, A)
A + A
>>> A + A
2*A
```
Core classes do not:
```python
>>> with evaluate(False):
>>>     expr1 = Add(1, 3)
>>>     expr2 = S.One + 3
>>> expr1
1 + 3
>>> expr2
1 + 3
```

# Suggestions
Every evaluatable classes should be able to take `evaluate` option, and `doit(deep=False)` should evaluate them. In other words, `self.doit(deep=False)` should return `self.func(*self.args, evaluate=True)` (more options may be passed by defining `_eval_doit` method).  

Evaluation design of matrix module seems good. It will be better to make core classes follow its design:
1. Prefer `evaluate=False` when classes are used.
```python
>>> Add(x, x)
x + x
>>> Add(x, x, evaluate=True)
2*x
>>> with evaluate(True):
>>>     print(Add(x, x))
2*x
```

2. Always evaluate the result when operators are used
```python
>>> x + x
2*x
>>> with evaluate(False):
>>>     print(x + x)
2*x
```

After every classes are made sure to take `evaluate` option, we can make every classes inherit `doit` from `Basic` and clean up the rest. This will make it easy to add such feature:
```python
>>> dx2dx = Derivative(x**2, x)
>>> expr = Add(dx2dx, dx2dx, evaluate=False)
>>> expr
Derivative(x**2, x) + Derivative(x**2, x)
>>>expr.doit(properties = [lambda x: isinstance(x, Derivative)]) # evaluate only Derivative, not Add
2*x + 2*x
```

# Task lists
__Add `evaluate` option to evaluatable classes__

- [x] Add `evaluate` to matrix classes (Done by #18765)
- [ ] Add `evaluate` to `Subs`
- [ ] Add `evaluate` to other classes (will be updated)

__Enable `doit(deep=False)` to return evaluated result__

- [x] Modify `AssocOp.doit` (Done by #18829, Modification proposed in #18873)
- [ ] Modify `Subs.doit`
- [ ] Modify `Application.doit` (Proposed in #18853)
- [ ] (will be updated)

__Make using operator always return evaluated result__
- [ ] Modify `Expr.__add__`, `Expr.__mul__`, etc
- [ ] Modify `Number.__add__`, `Number.__mul__`, etc
- [ ] (will be updated)

__Enhance `doit`__
- [ ] Make `doit` refer to new method, `_eval_doit`. (Proposed in #18873)
- [ ] Enable selective evaluation using `doit`. (Proposed in #18873)
- [ ] Make every classes inherit `Basic.doit`

__Make core prefer unevaluated result__
- [ ] Change every '`obj.func(*obj.args)`' syntaxes used in sympy to specify `evaluate` option
- [ ] Make `global_parameters.evaluate` to be `False` by default


