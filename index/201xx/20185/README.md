# 20185: Taking **kwargs as an argument in class Basic

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20185](https://github.com/sympy/sympy/issues/20185) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-10-02 |
| **Updated** | 2020-10-11 |

## Body

I was looking at the code of **Twave** (sympy.phyiscs.optics.waves) and found that currently we cannot give key worded arguments.
For example
`wave=TWave(amplitude=a, frequency=f, phase=p)` 
 gives an error
`
TypeError: __new__() got an unexpected keyword argument 'amplitude'
`
I looked at the parent's class finally leading upto **Basic**. I found that this class doesn't take **kwargs as argument. 
So I added **kwargs to the argument of ** __new___** .
`def __new__(cls, *args,**kwargs):`
      `  obj = object.__new__(cls)`
       ` obj._assumptions = cls.default_assumptions`
      `  obj._mhash = None  # will be set by __hash__ method.`
 ` obj._args = args  # all items in args must be Basic objects`
 `obj._kwargs=kwargs`   
` return obj`

I want to know why wasn't **kwargs implemented before ? And would it impose a problem if we did so now

