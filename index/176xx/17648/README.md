# 17648: Add a Decimal object 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17648](https://github.com/sympy/sympy/issues/17648) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-09-24 |
| **Updated** | 2021-06-21 |

## Body

It would be useful to have a Decimal object that works similar to Float but works with base-10 arithmetic. It can use the standard library `decimal` library as a backend, to do all the hard work, similar to how Float uses mpmath. You can already use `decimal` if you only want to do basic arithmetic, but there's no easy way to combine that with symbolic expressions without converting the decimal numbers to another representation (either Float or Rational). 

A problem would be how to handle evaluation outside of basic arithmetic. I think we can use the Float evaluation, making sure to return enough digits. I'm curious if @fredrik-johansson has any thoughts on this. 
