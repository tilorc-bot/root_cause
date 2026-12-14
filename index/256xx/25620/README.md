# 25620: Expression builder pattern for evaluation control

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25620](https://github.com/sympy/sympy/issues/25620) |
| **State** | open |
| **Labels** | `evaluate`, `unevaluated` |
| **Opened** | 2023-09-02 |
| **Updated** | 2023-09-08 |

## Body

## Problems of `evaluate=False`

### Passing `evaluate=evaluate` causes mistake

I have some examples taken from the ongoing development of LaTeX parser:

```python
    def relation(self, tokens):
        relation_type = tokens[1].type
        if relation_type == "EQUAL":
            return sympy.Eq(tokens[0], tokens[2])
        ...

    def add(self, tokens):
        return sympy.Add(tokens[0], tokens[2], evaluate=False)
```

where all other methods have `evaluate` implemented,
but forgot to implement at `Eq`

And also, the other mistake not easy to notice is that:

```python
        elif len(tokens) == 3:
            return sympy.Add(tokens[0], -tokens[2], evaluate=False)

    def mul(self, tokens):
        if len(tokens) == 2:
            return sympy.Mul(tokens[0], tokens[1], evaluate=False)
        elif len(tokens) == 3:
            return sympy.Mul(tokens[0], tokens[2], evaluate=False)
```

where unary negation `-tokens[2]` is used inside `sympy.Add(tokens[0], -tokens[2], evaluate=False)`, 
which causes that specific part to ignore the option and evaluate regardless.

So the major problem is

- `evaluate` keyword argument is optional, so someone can forget to implement that. It is logical error and cannot be detected by any means of lint, type checking, or runtime error.
- `evaluate` keyword cannot be used with arithmetic operators, `+, -, *`, so we can't use arithmetic operators of SymPy in this context. If someone is using that, it is always an logical error.

### Passing `evaluate=evaluate` is verbose

For example

```python
def dot_product(v1: list, v2: list):
    return Add(*(Mul(x, y) for x, y in zip(v1, v2)))
```
becomes
```python
def dot_product(v1: list, v2: list, evaluate=True):
    return Add(*(Mul(x, y, evaluate=evaluate) for x, y in zip(v1, v2)), evaluate=evaluate)
```

And this has 4 different sympy functions, so

```python
def pythagorian(x):
    return Add(Pow(sin(x), 2), Pow(cos(x), 2))
```

becomes much more worse like:

```python
def pythagorian(x, evaluate=False):
    return Add(Pow(sin(x, evaluate=evaluate), 2, evaluate=evaluate), Pow(cos(x, evaluate=evaluate), 2, evaluate=evaluate))
```

because there are 4 different sympy functions used, 
And there isn't any way to eliminate the verbosity, in any means, either by assigning to temporarily variables

```python
sinxpow2 = Pow(sin(x, evaluate=evaluate), 2, evaluate=evaluate)
cosxpow2 = Pow(cos(x, evaluate=evaluate), 2, evaluate=evaluate)
return Add(...)
```

or either by assigning to temporary lambda

```python
mysin = lambda x: sin(x, evaluate=False)
mycos = ...
...
return myadd(mypow(...), mypow(...))
```

## Suggestion: Expression builder

### Introduction

1. Try to write the following base classes `sympy/sandbox/abstract.py`

```python
from typing import Protocol
from sympy import Expr


class AritBuilder(Protocol):
    def add(self, *args) -> Expr:
        ...

    def mul(self, *args) -> Expr:
        ...

    def pow(self, base, expo, /) -> Expr:
        ...


class FunctionBuilder(AritBuilder, Protocol):
    def sin(self, arg, /) -> Expr:
        ...

    def cos(self, arg, /) -> Expr:
        ...

    def sqrt(self, arg, /) -> Expr:
        ...

    def log(self, base, expo, /) -> Expr:
        ...
```

Although they use the type annotations, it is not scary and can always be optional
You can switch to `Any` than `Expr` if SymPy has some problems of inferring some types.

2. Try to write the modules

`sympy/sandbox/evaluatefalse.py`
```python3
import sympy

def add(*args):
    return sympy.Add(*args, evaluate=False)

def mul(*args):
    return sympy.Mul(*args, evaluate=False)

def pow(base, expo):
    return sympy.Pow(base, expo, evaluate=False)

def sin(arg):
    return sympy.sin(arg, evaluate=False)

def cos(arg):
    return sympy.cos(arg, evaluate=False)

def sqrt(arg):
    return sympy.sqrt(arg, evaluate=False)

def log(base, expo):
    return sympy.log(base, expo, evaluate=False)
```

`sympy/sandbox/evaluatetrue.py`
```python3
import sympy

def add(*args):
    return sympy.Add(*args)

def mul(*args):
    return sympy.Mul(*args)

def pow(base, expo):
    return sympy.Pow(base, expo)

def sin(arg):
    return sympy.sin(arg)
# sin = sympy.sin
# from sympy import sin

def cos(arg):
    return sympy.cos(arg)

def sqrt(arg):
    return sympy.sqrt(arg)

def log(base, expo):
    return sympy.log(base, expo)
```

What we done so far, is that we split the sympy functions into `evaluate=False` and `evaluate=True`.

3. Write your functions that supports the optional evaluation

For example, `dot_product` can be implemented as:

```python3
from sympy.sandbox.abstract import AritBuilder, FunctionBuilder
from sympy.sandbox import evaluatefalse, evaluatetrue
import sympy


def dot_product(B: AritBuilder, v1: list, v2: list):
    return B.add(*(B.mul(x, y) for x, y in zip(v1, v2)))


dot_product(evaluatefalse, [1, 2, 3], [4, 5, 6])
# 1*4 + 2*5 + 3*6
dot_product(evaluatetrue, [1, 2, 3], [4, 5, 6])
# 32
```

The thing you notice is that module itself, goes to the function signature
and it allows that you can just switch the modules like `evaluatefalse` to give different effects of evaluation.

Similarly, the pythagorian identity function can also be implemented like this

```python3
def pythagorian(B: FunctionBuilder, x):
    return B.add(B.pow(B.sin(x), 2), B.pow(B.cos(x), 2))

pythagorian(evaluatefalse, sympy.S.Pi / 3)
# cos(pi/3)**2 + sin(pi/3)**2
pythagorian(evaluatetrue, sympy.S.Pi / 3)
# 1
```

The only thing you notice is that everything is changed to `B.add, B.mul, ...`
which may slightly be verbose, however, it should be familar for some people who may already used `sympy.sin, sympy.cos`.

However, the point I have is that, if we use `evaluate=False`, it should always be applied simultaneously, all true or all false.
So we can always substitute that keyword argument, with some form of object oriented programming, to encapsulate that keyword argument.

## Customization

We can also give the very general solution for user customizability,

For example, if some user want to evaluate only on `sin, cos, pow` but not on other functions,
users can customize the behavior very generally, and SymPy have little cost to support that generality.

`sympy/sandbox/evaluatesome.py`
```python
from sympy.sandbox.evaluatefalse import add, mul, sqrt, log
from sympy.sandbox.evaluatetrue import sin, cos, pow

__all__ = ['add', 'mul', 'pow', 'sin', 'cos', 'sqrt', 'log']
```

```python
from sympy.sandbox import evaluatesome

pythagorian(evaluatesome, sympy.S.Pi / 3)
# 1/4 + 3/4
```

Users may be able to do much more general thing, about changing the algebra of SymPy itself, than a simple control of evaluation, like:

`sympy/sandbox/evaluatetropical.py`
```python
import sympy

def add(*args):
    return sympy.Min(*args)

def mul(*args):
    return sympy.Add(*args)

def pow(base, n, /):
    return mul(*([base] * n))
```
```python
from sympy.sandbox import evaluatetropical

dot_product(evaluatetropical, [1, 2, 3], [4, 5, 6])
# 5
```

## Advantages

Safety:
- The pattern keeps everything about `evaluate=` cohesively in one place, like in a module or in a class, which makes it less prone to mistakes.
- This pattern is strongly type checkable, and can be more powerful if SymPy is static typed. If you can play around with `pyright` or `mypy` with the example, you may notice that it quickly raises warnings about type incompatibility, if `evaluate...` does not have some required function, or functions does not match the number of arguments, return types, ...

Generality:
- We achieve very general customization, and users can get detailed hint about how to customize that, if we use type system.

Performance:
- Except for having some additional function calls, there should be little or no performance cost for using this.

Verbosity:
- Although it seems like we need to write every 2 variants of SymPy functions, which evaluates and which does not, 
  however, if we properly support `evaluate=False` in SymPy, like in example `return Add(Pow(sin(x, evaluate=evaluate), 2, evaluate=evaluate), Pow(cos(x, evaluate=evaluate), 2, evaluate=evaluate))`
  there is no way to eliminate the verbosity in any means,
  So keeping the variants in one place, like modules, is optimal in that respect.

Backward Compatibility:
- It does not need to change any of the existing SymPy classes, and subsumes the existing `evaluate=False` option.

## Notes

- The usage of module systems, `Protocol` may look esoteric for some readers.
  I can easily implement my suggestion with traditional inheritance, ABC, ... however, I didn't like to do that 
  because I think that protocols and module systems are minimal with respect to other object-oriented solutions, and keeps many interesting properties (being singleton, need no construction, …) that starts to break when you use traditional object oriented programming.

- Although we can implement in more dynamic way, like inspecting sympy module by `__dir__` or `__dict__`, this can have some drawback (like losing the static type systm) and we can encounter other issues that happens dynamically, like false positives, naming conflicts, cyclic imports. 
  So I'd just suggest to define the builder functions for every list of sympy functions. Even if it looks a bit stupid, it should be very foolhardy.

- We can try to substitute bad function namings of SymPy, like `class sin, class Heaviside`, and make them consistent with `snake_case` if someone implements this.

This is my technical suggestion to replace `evaluate(False)`. 
I may receive any questions, if this fits the implementation like making `latex_parser` more cleaner,
or could apply in dirty corners of `evaluate` in SymPy.
