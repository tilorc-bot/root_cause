# 10062: Problems with repr() in IPython

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10062](https://github.com/sympy/sympy/issues/10062) |
| **State** | open |
| **Labels** | `IPython`, `printing` |
| **Opened** | 2015-10-29 |
| **Updated** | 2020-06-25 |

## Body

Hi all,

This is a bit marginal as to whether it's a SymPy issue or and IPython issue. I've been trying to get some objects to output with LaTeX rendering in IPython notebooks, and I have been getting some sort of  collision with the state of the sympy printing system (regardless of whether my objects actually use sympy). That is to say, if I call `sympy.init_printing()`, it can break the rendering of other objects. In general, is this to be expected? 

To be more concrete, here is a minimal example: Consider a `Parameter` class which knows how to render to LaTex using the IPython function `_repr_latex_()`:

```
class Parameter(object):
    def __init__(self, symbol):
        self.symbol = symbol
    def _repr_latex_(self):
        return '$'+self.symbol+'$'
```

If I create some instances of this, e.g.

```
density = Parameter('\\rho')
gravity = Parameter('g')
```

they output as expected. If I make a list of these, they do not render, as expected, since it is a list:

```
[gravity, density]
```

No matter, I can try to subclass the builtin `list` with a `_repr_latex_()` function:

```
class ParameterList(list):
    def _repr_latex_(self):
        string = '$'
        for n in range(len(self)):
            string += self.__getitem__(n).symbol
            if n != len(self)-1:
                string += ', '
        string += '$'
        return string
```

and this allows me to do what I want with interactive IPython development:

```
plist = ParameterList([density,gravity])
plist
```

which nicely renders the list.

My  problem is, when `sympy.init_printing()` is called, this code breaks. Instead of printing a list of LaTeX typeset strings, it seems to fall back on the default python list `__repr__()`. Browsing through the sympy codebase, it seems that the printing functionality is pretty complicated. Is there reason to expect that it would break the behavior of non-sympy-related code? Any suggestions for how to fix this?

