# 26164: Support for NumPy-arrays and/or integers in `SOPform` etc

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26164](https://github.com/sympy/sympy/issues/26164) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2024-02-02 |
| **Updated** | 2024-02-10 |

## Body

Just stumbled upon this.

I wanted to create a Boolean function from a truth table that I happened to create using numpy and encountered the following two problems:

The check here:
https://github.com/sympy/sympy/blob/ac42c1da3f4888b9bdaf65e83184a4fb9d334e02/sympy/logic/boolalg.py#L2393-L2394
gave an error since one cannot check if numpy arrays are empty like that.

Converting the numpy-array to a list (easy enough) gave an error here:
https://github.com/sympy/sympy/blob/ac42c1da3f4888b9bdaf65e83184a4fb9d334e02/sympy/logic/boolalg.py#L2307-L2330
as the numpy.int64 did not match and of the types.

Not a big deal, and SymPy is not dependent on NumPy for sure, but it would still be convenient if this worked. Not so clear how to solve it in a transparent way though...

Maybe for the second case one can check if NumPy is available and if so check if the content is a NumPy int and cast it to a Python int?
