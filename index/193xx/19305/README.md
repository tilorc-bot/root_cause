# 19305: Counting the number of steps taken in expand()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19305](https://github.com/sympy/sympy/issues/19305) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-13 |
| **Updated** | 2020-05-14 |

## Body

Is it possible to obtain an accurate count of the number of rewrite operations used in the expand() function? 

For a given unexpanded polynomial, 

( ( z ** 3 ) + ( ( x * ( x + ( y * y ) ) ) * y ) ) + ( ( ( 1 + ( x + z ) ) + 1 ) * 1 )
I can call expand() on this expression. This produces 
x ** 2 * y + x * y  ** 3 + x + z ** 3 + z + 2. 

However, I would like some way of quantifying how many steps were taken in the rewriting process. Is this possible?
