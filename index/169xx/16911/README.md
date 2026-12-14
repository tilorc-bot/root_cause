# 16911: [Discussion]NumPy-like behavior in Array module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16911](https://github.com/sympy/sympy/issues/16911) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2019-05-27 |
| **Updated** | 2019-05-31 |

## Body

The idea comes originally from this issue #15464.
I have noticed that the initialization of an `Array`, in some case, accepts only a sequence of int, rather than a tuple like we do in NumPy.
```
>>> from sympy.tensor.array import MutableDenseNDimArray
>>> MutableDenseNDimArray.zeros(2, 3)
[[0, 0, 0], [0, 0, 0]]
>>> MutableDenseNDimArray.zeros((2, 3))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "D:\CodeHouse\Python\sympy\sympy\tensor\array\dense_ndim_array.py", line 62, in zeros
    return cls._new(([0]*list_length,), shape)
TypeError: can't multiply sequence by non-int of type 'tuple'
```
@Upabjojr has also noticed a difference of behavior between SymPy and NumPy. I would give the floor to him so that the problem can be illustrated clearly. (Thank you!)

In my opinion, it would be good if we follow the example of NumPy in syntax and behaviors of `Array`. Besides, as far as I know, `Array` module is recently created, so it could be eligible to some changes. 

Based on this topic, what do you think about it? 
