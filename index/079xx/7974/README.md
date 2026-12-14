# 7974: Add convenience class for saving/loading a set of sympy expressions  in human readable format.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7974](https://github.com/sympy/sympy/issues/7974) |
| **State** | open |
| **Labels** | `Enhancement`, `utilities` |
| **Opened** | 2014-09-04 |
| **Updated** | 2019-03-24 |

## Body

Pickle does work if you are careful, but it isn't human readable and often there are issues when loading expressions that are tricky to new users. I wrote a quick convenience class to automate this. I'd like to hear your thoughts if this should be included in sympy.

``` python
import re
import sympy


class SympyDict(dict):
    """
    This saves a dictonary of sympy expressions to a file
    in human readable form.
    >>> a, b = sympy.symbols('a, b')
    >>> d = SympyDict({'a':a, 'b':b})
    >>> d.save('name.sympy')
    >>> del d
    >>> d2 = SympyDictd.load('name.sympy')
    """

    def __init__(self, *args, **kwargs):
        super(SympyDict, self).__init__(*args, **kwargs)

    def __repr__(self):
        d = dict(self)
        for key in d.keys():
            d[key] = sympy.srepr(d[key])
        # regex is just used here to insert a new line after
        # each dict key, value pair to make it more readable
        return re.sub('(: \"[^"]*\",)', r'\1\n',  d.__repr__())

    def save(self, file):
        with open(file, 'wb') as savefile:
            savefile.write(self.__repr__())

    @classmethod
    def load(cls, file_path):
        with open(file_path, 'r') as loadfile:
            exec('d =' + loadfile.read())
        d = locals()['d']
        for key in d.keys():
            d[key] = sympy.sympify(d[key])
        return cls(d)
```

This is what the saved human readable form looks like for a more complicated example:

```
{'A': "MutableDenseMatrix([[Integer(0), Integer(1)], [Mul(Symbol('g'), Pow(Symbol('l'), Integer(-1)), cos(Function('theta')(Symbol('t')))), Integer(0)]])",
 'tau': "Function('tau')",
 'B': "MutableDenseMatrix([[Integer(0)], [Mul(Pow(Symbol('l'), Integer(-2)), Pow(Symbol('m'), Integer(-1)))]])",
 'g': "Symbol('g')",
 'rhs': "MutableDenseMatrix([[Derivative(Function('theta')(Symbol('t')), Symbol('t'))], [Mul(Pow(Symbol('l'), Integer(-2)), Pow(Symbol('m'), Integer(-1)), Add(Mul(Symbol('g'), Symbol('l'), Symbol('m'), sin(Function('theta')(Symbol('t')))), Function('tau')(Symbol('t'))))]])",
 'm': "Symbol('m')",
 'l': "Symbol('l')",
 'u_vect': "MutableDenseMatrix([[Function('tau')(Symbol('t'))]])",
 'x_vect': "MutableDenseMatrix([[Function('theta')(Symbol('t'))], [Derivative(Function('theta')(Symbol('t')), Symbol('t'))]])",
 'theta': "Function('theta')"}
```

