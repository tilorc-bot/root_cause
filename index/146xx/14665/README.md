# 14665: Computing the nullspace of a moderate matrix blows up RAM

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14665](https://github.com/sympy/sympy/issues/14665) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2018-04-27 |
| **Updated** | 2019-02-11 |

## Body

I am trying to find a basis for the nullspace of some matrix $A$ in sympy of size (384, 120). 
When calling  
A.nullspace()
The RAM usage keeps rising until it crashes, even on a machine with 400 GB free RAM. 

The matrix consists of elements that are just 1,-1,0 and mostly zero.
I create the matix like this:
A = sympy.Matrix(vectors_list)

where every element of vectors_list is a tuple of elements of type sympy.core.numbers.
I tried setting the environment variables 
"SYMPY_USE_CACHE", "SYMPY_INT_TRACE" to "no"
and it did not make a change.

I posted here a txt file containing a reproducible matrix with the bug: https://groups.google.com/forum/m/#!topic/sympy/R5DQsaIDJbg
