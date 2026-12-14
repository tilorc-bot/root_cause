# 14582: Coset Enumeration does not work for Mathieu group M12

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14582](https://github.com/sympy/sympy/issues/14582) |
| **State** | open |
| **Labels** | `combinatorics` |
| **Opened** | 2018-03-31 |
| **Updated** | 2021-09-22 |

## Body

@valglad  @luzpaz  @asmeurer 

A presentation of the Mathieu group M12 is

```
<a, b, c | a^11 = b^2 = c^2 = (ab)^3 = (ac)^3 = (bc)^10 = aabcbcaCBCB = 1>
```
where `Bb=bB=1`, `cC=Cc=1`.

![m12](https://user-images.githubusercontent.com/23307174/38165516-2f2b6ade-3547-11e8-83a5-d02d83f044c9.png)


Here is the code:

```
    from sympy.combinatorics.free_groups import free_group
    from sympy.combinatorics.fp_groups import FpGroup, coset_enumeration_r

    F, a, b, c = free_group("a, b, c")
    f = FpGroup(F, [a**11, b**2, c**2, (a*b)**3, (a*c)**3, (b*c)**10,
                    a*a*b*c*b*c*a*c**-1*b**-1*c**-1*b**-1])
    C = coset_enumeration_r(f, [])
    C.compress()
    print(len(C.table))  # =95040
```
The code runs for ever and does not give the expected output `95040`.

Note this is a very "tough" example for the HLT relator-based algorithm, the generated cosets are about 570000 before compression, and it should be 95040 after compression. 

I wrote a simpler version of code and it gives the right output, but I don't know why sympy doesn't work ...
