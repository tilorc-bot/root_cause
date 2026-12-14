# 24484: 'One' object does not have the attributes 'real' and 'imag', but matches numbers.Complex class of Python

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24484](https://github.com/sympy/sympy/issues/24484) |
| **State** | open |
| **Labels** | `core.numbers` |
| **Opened** | 2023-01-09 |
| **Updated** | 2023-01-10 |

## Body

# Description
The singelton object 'One' in sympy.core.numbers does not have the attributes 'real' and 'imag', even though it is an instance of Python's numbers.Complex class. 
I can imagine that this problem occurs for other number type combinations of Sympy and Python as well. This I haven't checked.

# Minimal example
Here is a minimal example of the error:


```
import numbers
import sympy as sp

one = sp.sympify(1)
assert isinstance(one, sp.core.numbers.One)
assert isinstance(one, numbers.Complex)  

# according to Python docs, a complex number has a real part as an attribute
print(one.real)  # AttributeError: 'One' object has no attribute 'real'
```

# Details
- Python Version 3.10
- Sympy Version 1.1
