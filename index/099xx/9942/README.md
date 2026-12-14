# 9942: Indexed has no assumtions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9942](https://github.com/sympy/sympy/issues/9942) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2015-10-01 |
| **Updated** | 2019-03-20 |

## Body

Hi,
I'm trying to write a  nested Indexed object

> > > block = Idx('blk',Symbol('nblock',integer= True))
> > > go = Indexed('temp_min', [block])
> > > go_max = Indexed('temp_max', [block])
> > > g2 = Idx('i0',[go,go_max])
> > > nested_indes = Indexed('nestind',block,g2)
> > > it throws the following error:

g2 = Idx('i0',[go,go_max])
File "/usr/local/lib/python3.4/dist-packages/sympy/tensor/indexed.py", line 506, in **new**
raise TypeError("Idx object requires integer bounds.")
TypeError: Idx object requires integer bounds

I tried this,

> > > block = Idx('blk',Symbol('nblock',integer= True))
> > > go = Indexed('temp_min', [block])
> > > go.is_integer = True
> > > This gives the error:
> > > can't set attribute

This worked fine on the version of sympy which comes with Ubuntu repository but not from the one i downloaded from sympy.

Am I, missing something. 

