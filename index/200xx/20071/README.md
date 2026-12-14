# 20071: Inaccurate results with operations between Floats of different precisions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20071](https://github.com/sympy/sympy/issues/20071) |
| **State** | open |
| **Labels** | `core.evalf`, `floats` |
| **Opened** | 2020-09-11 |
| **Updated** | 2020-09-18 |

## Body

```python
>>> a = N(pi)
3.14159265358979
>>> b = Float('2.14159', 6)
2.14159
>>> a - b
1.00000253518159
```

Shouldn't this output to `1.00000265358979` instead?

If I understand correctly this is due to how mpmath works/is used internally. It should be possible to make it so that only the precise bits are operated with, leaving everything else intact, right?

---

Also a suggestion, I don't know if this may help, but can you consider allocating a few bits for extra precision?

To make myself clear what I'm suggesting is to consider a float to be precise to it's precision minus say 20-30 bits. This might result in better precision overall, and wouldn't really be hard to implement.
 
Say you have the normal 53-bit float, it'll be stored in memory with 53-bits and all operations will also be carried out at the same size. But only the precise bits are displayed, so the remainng bits are rounded off. (only for display, it'll still be stored/used at the same size, here 53 bits)

I feel like this would result in much better precision and accuracy.

For example currently:

```python
>>> Float('456.457') - Float('456')
0.456999999999994
``` 

But if the Float is considered precise to say only 9 decimal places, it would be rounded off to the correct answer `0.457000000` when being displayed.
