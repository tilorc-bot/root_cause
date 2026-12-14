# 11471: Can't override division operator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11471](https://github.com/sympy/sympy/issues/11471) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2016-08-04 |
| **Updated** | 2019-03-13 |

## Body

I'm using Sympy to evaluate symbolic expressions provided by users, but the division operator isn't behaving like any other mathematical operator. When evaluating an expression on objects with overridden operators, I get the expected result for addition, subtraction, and multiplication, but not division. The code below illustrates my problem:

```
import sympy
import numpy

class NewMath(int):

    def __add__(self, other):
        print "Adding!"
        return

    def __sub__(self, other):
        print "Subtracting!"
        return

    def __mul__(self, other):
        print "Multiplying!"
        return

    def __div__(self, other):
        print "Dividing!"
        return

    def __pow__(self, other):
        print "Pow!"
        return

three = NewMath(3)
four = NewMath(4)

three + four
three - four
three * four
three / four

# Override sympys default math
func_map = {'+':NewMath.__add__,
            '/':NewMath.__div__}

lambda_args = [sympy.Symbol(arg) for arg in ['three', 'four']]

print "Now sympy math:"
lambda_addition = sympy.lambdify(lambda_args, sympy.Symbol('three') + sympy.Symbol('four'), modules=func_map)
lambda_addition(three, four)

lambda_subtraction = sympy.lambdify(lambda_args, sympy.Symbol('three')  - sympy.Symbol('four'), modules=func_map)
lambda_subtraction(three, four)

lambda_multiplucation = sympy.lambdify(lambda_args, sympy.Symbol('three')  * sympy.Symbol('four'), modules=func_map)
lambda_multiplucation(three, four)

lambda_division = sympy.lambdify(lambda_args, sympy.Symbol('three')  / sympy.Symbol('four'), modules=func_map)
lambda_division(three, four)

```

And the output: 

```
Adding!
Subtracting!
Multiplying!
Dividing!
Now sympy math:
Adding!
Subtracting!
Multiplying!
0.75
```

I know the division operator is common gotcha, but the docs seemed to indicate that everything was fine as long as the `/` was operating on symbols and not ints. Also, I know that division is represented by multiplication by a reciprocal, but not even my custom `__pow__` function is being triggered. What's going on here? I'm using sympy 1.0 on python 2.7. [This question is cross posted at stackoverflow](http://stackoverflow.com/questions/38763772/overriding-the-division-operator-when-lambdifying-symbolic-expressions-in-sympy).

