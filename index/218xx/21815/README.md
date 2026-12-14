# 21815: codegen export to C | superfluous "1.0" as in x*1.0/y for x/y

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21815](https://github.com/sympy/sympy/issues/21815) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2021-08-03 |
| **Updated** | 2021-08-18 |

## Body

Hello, 

I have been using sympy codegen to export sympy code to C. 
In a new project, I've encountered the following issue of the form

`rhs_expr = x*(r*r*r)**(-1) `

is exported by codegen as 

`y6 = x*1.0/(r*r*r);`

The "1.0" in the above expression has two issues for me:

1. It is superfluous

2.  In C I am using an extended precision library that requires a specialized data type.

Re the SymPy mailing list discussion:

https://groups.google.com/g/sympy/c/wzz4DVWMRF8

"The 1.0 is currently hard-coded in the C code printer
https://github.com/sympy/sympy/blob/aa538a209d66b45eb73d9579fa0d088fe0adf220/sympy/printing/c.py#L284


