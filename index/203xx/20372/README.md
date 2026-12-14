# 20372: Inequality Relational expressions appear to be implemented in a nonsymmetrical way

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20372](https://github.com/sympy/sympy/issues/20372) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2020-11-02 |
| **Updated** | 2020-11-04 |

## Body

Hi Sympy team!

I am trying to define subclasses of Symbols that (among other things) have certain assumptions fixed via properties.
However, my approach results in different results when using two alternative but equivalent representations of inequalities:

```python
import sys
import sympy


python_version = f'{sys.version = }'
print(python_version)
print('=' * len(python_version))
print()
sympy_version = f'{sympy.__version__ = }'
print(sympy_version)
print('=' * len(sympy_version))
print()


class mySym(sympy.Symbol):
    """Some nonnegative symbol."""

    def __new__(cls, name):
        return super().__new__(cls, name, real=True)

    @property
    def is_negative(self):
        return False

    @property
    def is_nonnegative(self):
        return True

    @property
    def is_positive(self):
        return None 

    @property
    def is_nonpositive(self):
        return None


def test_relational_expressions(sym):
    name = f'{sym = }'
    print(name)
    print('=' * len(name))
    print(f'{sym.is_negative = }')
    print(f'{sym.is_nonnegative = }')
    print(f'{sym.is_positive = }')
    print(f'{sym.is_nonpositive = }')
    print(f'{0 <= sym = }')
    print(f'{sym >= 0 = }')
    print(f'{sympy.Le(0, sym) = }')
    print(f'{sympy.Ge(sym, 0) = }')
    print()


test_relational_expressions(mySym('my_s'))
test_relational_expressions(sympy.Symbol('s', real=True, negative=False))
```

Which gives the following output:

```python
sys.version = '3.8.6 (default, Oct 26 2020, 10:57:18) \n[Clang 12.0.0 (clang-1200.0.26.2)]'
===========================================================================================

sympy.__version__ = '1.6.2'
===========================

sym = my_s
==========
sym.is_negative = False
sym.is_nonnegative = True
sym.is_positive = None
sym.is_nonpositive = None
0 <= sym = my_s >= 0
sym >= 0 = my_s >= 0
sympy.Le(0, sym) = True
sympy.Ge(sym, 0) = my_s >= 0

sym = s
=======
sym.is_negative = False
sym.is_nonnegative = True
sym.is_positive = None
sym.is_nonpositive = None
0 <= sym = True
sym >= 0 = True
sympy.Le(0, sym) = True
sympy.Ge(sym, 0) = True
```

I expected the last four lines of the output for `my_sym` to be `True` as in the case with the Sympy symbol, but evidently they are not.
This appears to be unwanted behavior to me. If not maybe someone could point out to me how to make the class definition work (i.e., allow for automatic simplification) without a makeshift solution such as calling `solve` as this wouldn't be an option in my application.
