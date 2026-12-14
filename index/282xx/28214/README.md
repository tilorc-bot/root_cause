# 28214: Fails to factor trig expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28214](https://github.com/sympy/sympy/issues/28214) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-07-06 |
| **Updated** | 2025-07-07 |

## Body

Here is a factorable trig expression:

```python
expr = sin(a)**2 + sin(b)**2 * cos(a)**2 - (sin(a)*cos(c) + sin(b)*sin(c)*cos(a))**2
```

Wolfram Alpha seems to have no problem with it:

```
TrigFactor[Sin[a]^2 + Cos[a]^2 Sin[b]^2 - (Cos[c] Sin[a] + Cos[a] Sin[b] Sin[c])^2]
```
Output:
> Result:
> `1/16*(-sin(a - b - c) + sin(a + b - c) - sin(a - b + c) + sin(a + b + c) - 2*cos(a - c) + 2*cos(a + c))**2`
>
> Alternate form:
> `(cos(a)*sin(b)*cos(c) - sin(a)*sin(c))**2`

However, using sympy, it seems like whatever I throw at it, it fails to find any factorization. I've tried `factor`, `factor(expand(...))`, `simplify`, etc. Am I doing something wrong or is sympy unable to factor trig expressions?

Use-case: this factorable expression happens to be under a square root in a larger expression, which causes the square root to never be eliminated, and simplification to fail, causing further problems when I try to check if the result is equal to another result via subtraction and checking for zero. Basically, this whole simplification failure causes the erroneous result that two expressions are not equal when they should be.

I.e., the second assertion in the following:
```python
factored = (cos(a)*sin(b)*cos(c) - sin(a)*sin(c))**2

assert simplify(expr - factored).is_zero  # This one passes!

assert simplify(sqrt(expr) - sqrt(factored)).is_zero  # this one fails
```

fails (even with `real=True` for all the variables).
