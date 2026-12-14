# 25421: String 'product' is not recognized as ```Symbol``` with ```sympy.sympify``` method

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25421](https://github.com/sympy/sympy/issues/25421) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-25 |
| **Updated** | 2023-07-25 |

## Body

# Description
I'm using (awesome!) sympy to work with biochemical models. I directly parse string equations to work with them symbolically.
When the equation to be parsed contains the string "product", ```sympy.sympify()``` raises a TypeError, since "product" is not treated as a symbol.

# Example
```python
import sympy

sympy.sympify("0.5 * product")

#######

ValueError                                Traceback (most recent call last)
ValueError: Error from parse_expr with transformed code: "Float ('0.5' )*product "

The above exception was the direct cause of the following exception:
#...

TypeError: unsupported operand type(s) for *: 'Float' and 'function'
```

# Expected behavior
```sympy.sympify("0.5 * product")``` should work in the same way as using ```sympy.Symbol("product") * 0.5```

Or is it intentional that ```sympy.sympify("product")``` yields ```<function sympy.concrete.products.product(*args, **kwargs)>```


