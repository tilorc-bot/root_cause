# 17600: Make the properties in the Sphinx documentation look separate from the class docstring

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17600](https://github.com/sympy/sympy/issues/17600) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2019-09-09 |
| **Updated** | 2019-09-09 |

## Body

For example at https://docs.sympy.org/dev/modules/functions/special.html#sympy.functions.special.hyper.hyper, if you scroll down, it looks like the properties "ap", "argument", and so on are part of the class docstring. There should be a clearer delineation of where the class docstring ends and the separate docstrings for the properties and methods. 

I'm not sure how exactly it should look to make this clearer. Does anyone have any suggestions? Maybe the definition line (the line that says "class" or "properties" or whatever) should stand out better somehow, so it is clearer that the property is a new definition. 

CC @sympy/gsod 
