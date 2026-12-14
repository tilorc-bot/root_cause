# 13652: lambdify improvement via Direct mappings from Sympy Operations to Numpy/Scipy/ect.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13652](https://github.com/sympy/sympy/issues/13652) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2017-11-30 |
| **Updated** | 2019-02-27 |

## Body

Tried using pycode and its scipy code with just the binomial coefficient and it did not work. And `lambdify` is just not verbose enough. So here is my prototype of a way to verbosely define the mappings between sympy mathematical operations and their respective main numerical python implementation by means of defining the mapping as a dunder method in the sympy operations class definition. I am more of front-end user then developer so this is the best I know how to do at the moment

https://github.com/GProtoZeroW/PythonToolForge/blob/master/SympyNumericalBinding.ipynb
