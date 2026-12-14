# 20505: Hard to find documentation for symbols function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20505](https://github.com/sympy/sympy/issues/20505) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2020-11-29 |
| **Updated** | 2021-03-15 |

## Body

Hi there,

As a beginner learning sympy, I find it difficult to find clear documentation for the basic function "symbols". Yes, from https://docs.sympy.org/latest/gotchas.html#variables we can know something about the symbols function, but I bet it is not all.

By meaning "documentation", I mean a formal specification of the input variables, output variables and the functions of "symbols" can achieve, rather than just a number of example saying exact examples of codes and then letting readers of your package to find out what all the usages of a function are. To give an example, I would sincerely suggest that we provide documentation such as: 

```
symbols(names,**kwargs) : A function that returns symbolic variables to be used in expressions, names means the python variables to be used as symbolic calculation variables. kwargs can be:

- cls: For specifying the class of variables. cls=Function for example specifies these variable names should be used as functions.
- sympy variable assumptions: such as real=True, for specifying assumptions of variables. see: https://docs.sympy.org/latest/modules/core.html#module-sympy.core.assumptions for details
- seq: Can be True or False, meaning whether to turn the named variables into a sequence of variable for iterations.
- etc.
```

Although I sincerely know symbols is a fundamental function for sympy, but there is no reason that formal official documentation is absent for this function. 
