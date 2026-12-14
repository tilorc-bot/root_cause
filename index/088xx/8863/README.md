# 8863: Logical operators precedence in the sympy.logic module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8863](https://github.com/sympy/sympy/issues/8863) |
| **State** | open |
| **Labels** | `Documentation`, `logic` |
| **Opened** | 2015-01-21 |
| **Updated** | 2017-08-15 |

## Body

In sympy, probably the implication operators (>> and <<) have higher precedence than the AND , OR , and NOT operators. For example:

``` Python
>>> from sympy import *
>>> false & true >> true
False
```

In this case, if the AND operator (&) had higher precedence than the implication operator (>>), the result would be True.

But the Wikipedia says that AND, OR, and NOT operators actually have higher precedence than the implication operators (http://en.wikipedia.org/wiki/Logical_connective#Order_of_precedence).

I guess the reason for this problem is because the code in boolalg.py overloads the operators | (bitwise OR) , ! (bitwise NOT), & (bitwise AND), >> (right shift), and << (left shift) of Python. And hence, it must conform to the precedence rules of Python.  And in Python, shift operators have higher precedence than other bitwise operators. That explains why in sympy, the implication operators (>> and <<) have higher precedence than the AND , OR , and NOT operators. 

I don't know if there is any easy fix for this. Because Python doesn't allow you to change the precedence rules (http://stackoverflow.com/questions/11811051/change-operator-precedence-in-python)

