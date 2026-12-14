# 26221: Reconsider continuation characters printed in line-wrapped pprint() output

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26221](https://github.com/sympy/sympy/issues/26221) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-02-13 |
| **Updated** | 2025-04-14 |

## Body

In https://github.com/sympy/sympy/pull/25673, the pretty printer was changed to add a bunch of `↪` characters. IMO we should reconsider this before the next release. There are several comments on that PR saying that they don't like the behavior. This makes pretty printed output look like this

```
>>> pprint(result[X])
                                     2                                                                                                                                    ↪
                                  sin (t)⋅cos(2⋅t)                                                                    2⋅sin(t)⋅sin(2⋅t)⋅cos(t)                            ↪
───────────────────────────────────────────────────────────────────────────────────── - ───────────────────────────────────────────────────────────────────────────────── ↪
   2                               2           2                               2           2                               2           2                               2  ↪
sin (t) - 3⋅sin(t)⋅sin(2⋅t) + 2⋅sin (2⋅t) + cos (t) - 3⋅cos(t)⋅cos(2⋅t) + 2⋅cos (2⋅t)   sin (t) - 3⋅sin(t)⋅sin(2⋅t) + 2⋅sin (2⋅t) + cos (t) - 3⋅cos(t)⋅cos(2⋅t) + 2⋅cos ( ↪

↪                                                                                                                                      2                                  ↪
↪                                      sin(t)⋅sin(2⋅t)⋅cos(2⋅t)                                                                   2⋅sin (2⋅t)⋅cos(t)                      ↪
↪ ──── - ───────────────────────────────────────────────────────────────────────────────────── + ──────────────────────────────────────────────────────────────────────── ↪
↪           2                               2           2                               2           2                               2           2                         ↪
↪ 2⋅t)   sin (t) - 3⋅sin(t)⋅sin(2⋅t) + 2⋅sin (2⋅t) + cos (t) - 3⋅cos(t)⋅cos(2⋅t) + 2⋅cos (2⋅t)   sin (t) - 3⋅sin(t)⋅sin(2⋅t) + 2⋅sin (2⋅t) + cos (t) - 3⋅cos(t)⋅cos(2⋅t)  ↪

↪                                                      2                                                                                              2                   ↪
↪                                                   cos (t)⋅cos(2⋅t)                                                                        cos(t)⋅cos (2⋅t)              ↪
↪ ───────────── - ───────────────────────────────────────────────────────────────────────────────────── + ─────────────────────────────────────────────────────────────── ↪
↪        2           2                               2           2                               2           2                               2           2                ↪
↪ + 2⋅cos (2⋅t)   sin (t) - 3⋅sin(t)⋅sin(2⋅t) + 2⋅sin (2⋅t) + cos (t) - 3⋅cos(t)⋅cos(2⋅t) + 2⋅cos (2⋅t)   sin (t) - 3⋅sin(t)⋅sin(2⋅t) + 2⋅sin (2⋅t) + cos (t) - 3⋅cos(t)⋅ ↪

↪
↪
↪ ──────────────────────
↪                 2
↪ cos(2⋅t) + 2⋅cos (2⋅t)
```

and

```
>>> pprint(10**200)
1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 ↪

↪ 00000000000000000000000000000000
```

When Unicode printing is disabled, `>` is used instead, which is particularly confusing:

```
>>> pprint(result[X], use_unicode=False)
                                     2                                                                                                                                    >
                                  sin (t)*cos(2*t)                                                                    2*sin(t)*sin(2*t)*cos(t)                            >
------------------------------------------------------------------------------------- - --------------------------------------------------------------------------------- >
   2                               2           2                               2           2                               2           2                               2  >
sin (t) - 3*sin(t)*sin(2*t) + 2*sin (2*t) + cos (t) - 3*cos(t)*cos(2*t) + 2*cos (2*t)   sin (t) - 3*sin(t)*sin(2*t) + 2*sin (2*t) + cos (t) - 3*cos(t)*cos(2*t) + 2*cos ( >

>                                                                                                                                      2                                  >
>                                      sin(t)*sin(2*t)*cos(2*t)                                                                   2*sin (2*t)*cos(t)                      >
> ---- - ------------------------------------------------------------------------------------- + ------------------------------------------------------------------------ >
>           2                               2           2                               2           2                               2           2                         >
> 2*t)   sin (t) - 3*sin(t)*sin(2*t) + 2*sin (2*t) + cos (t) - 3*cos(t)*cos(2*t) + 2*cos (2*t)   sin (t) - 3*sin(t)*sin(2*t) + 2*sin (2*t) + cos (t) - 3*cos(t)*cos(2*t)  >

>                                                      2                                                                                              2                   >
>                                                   cos (t)*cos(2*t)                                                                        cos(t)*cos (2*t)              >
> ------------- - ------------------------------------------------------------------------------------- + --------------------------------------------------------------- >
>        2           2                               2           2                               2           2                               2           2                >
> + 2*cos (2*t)   sin (t) - 3*sin(t)*sin(2*t) + 2*sin (2*t) + cos (t) - 3*cos(t)*cos(2*t) + 2*cos (2*t)   sin (t) - 3*sin(t)*sin(2*t) + 2*sin (2*t) + cos (t) - 3*cos(t)* >

>
>
> ----------------------
>                 2
> cos(2*t) + 2*cos (2*t)
```

Making line wrapping from pprint() more clear would be useful, especially for very tall equations. But I'm not convinced that this particular change is the right approach. 
