# 12045: nsimplify uses unusual algorithm for converting Float to Rational

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12045](https://github.com/sympy/sympy/issues/12045) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2017-01-13 |
| **Updated** | 2018-06-20 |

## Body

I'm wondering why nsimplify doesn't convert Float to Rational exactly:

```
In [12]: nsimplify(pi.evalf(100)).evalf(100) == pi.evalf(100)
Out[12]: False

In [13]: Rational(pi.evalf(100)).evalf(100) == pi.evalf(100)
Out[13]: True

In [14]: nsimplify(pi.evalf(100))
Out[14]:
785398163397448309615660845819875721049292349843776455243736148076954101571552249657008706335529267
───────────────────────────────────────────────────────────────────────────────────────────────────
250000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000

In [15]: Rational(pi.evalf(100))
Out[15]:
109943212936596175505913298521620533097335915961174408408712911656578469374718859347550214371967627157
──────────────────────────────────────────────────────────────────────────────────────────────────────
34996011596528190789960035633881941845650710894291398982812329702559247987190014771576210832368861184
```

As you can see, `Rational` uses the exact representation:

```

In [16]: pi.evalf(100)._mpf_
Out[16]:
(0,
 mpz(109943212936596175505913298521620533097335915961174408408712911656578469374718859347550214371967627157),
 -334,
 336)

In [17]: 109943212936596175505913298521620533097335915961174408408712911656578469374718859347550214371967627157*2**S(-334)
Out[17]:
109943212936596175505913298521620533097335915961174408408712911656578469374718859347550214371967627157
──────────────────────────────────────────────────────────────────────────────────────────────────────
34996011596528190789960035633881941845650710894291398982812329702559247987190014771576210832368861184
```

The [`_real_to_rational`](https://github.com/sympy/sympy/blob/0a98993c722628ae6c63ad6212d8473108ebc362/sympy/simplify/simplify.py#L1322) function does something different, and I'm unclear why. 

@smichr I think you wrote this code. Do you know why it does what it does?
