# 17205: Use validated strict numpydoc format

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17205](https://github.com/sympy/sympy/issues/17205) |
| **State** | open |
| **Labels** | `Documentation`, `GSoD` |
| **Opened** | 2019-07-16 |
| **Updated** | 2023-01-25 |

## Body

This was mentioned on the numpy mailing list:
https://mail.python.org/pipermail/numpy-discussion/2019-July/079843.html
```
In pandas we've been, for more than a year now, enforcing a stricter
numpydoc standard. And we've got a script to help with it, which validates
things like capitalization and punctuation of paragraphs, the documented
parameters (they must match the ones in the signature, have both a type and
a description...), PEP-8 of the standards, and many more things, so all our
docstrings are consistent.
```
Maybe we could borrow that script from them and use it to validate pull requests.

Related: #15375 
