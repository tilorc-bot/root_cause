# 25432: SymPy numbers and NumPy interoperability

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25432](https://github.com/sympy/sympy/issues/25432) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-27 |
| **Updated** | 2023-07-30 |

## Body


Is there a way I could configure NumPy or SymPy so that NumPy functions would accept SymPy numbers (e.g. sympy.Rational)?

For example:
```python
>>> import numpy as np
>>> import sympy
>>> np.linspace(0, sympy.Rational(1,2), 2)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<__array_function__ internals>", line 180, in linspace
  File "C:\Users\idank\mambaforge\lib\site-packages\numpy\core\function_base.py", line 130, in linspace
    dt = result_type(start, stop, float(num))
  File "<__array_function__ internals>", line 180, in result_type
TypeError: Cannot interpret '0.500000000000000' as a data type

>>> np.isnan(sympy.Rational(1,2))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: ufunc 'isnan' not supported for the input types, and the inputs could not be safely coerced to any supported types according to the casting rule ''safe''
```

Background:
I'm using IPython+SymPy+NumPy as a calculator ([details](https://github.com/idanpa/calcpy)).
For convenience, I automatically convert all divisions and floats to sympy.Rational
(and display results both as fractions and as decimals)
After such conversions stuff like np.log(2.33) fails.

(SymPy version 1.12, NumPy version 1.25.1)

From the discussion: https://groups.google.com/g/sympy/c/dNyL-zvmA1I
