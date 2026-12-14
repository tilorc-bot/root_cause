# 18678: OverflowError: Python int too large to convert to C long

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18678](https://github.com/sympy/sympy/issues/18678) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2020-02-17 |
| **Updated** | 2020-02-19 |

## Body

I'm trying to find the factors of z = 10**313+1.
I have removed the smaller factors and have left the C230: z = 
42833860072878954404824009229564433270071319650781126324877117522907396604403522744483579046857079731753552239073198452458579773288502846006554974668692035225247494507454866634642274246887388607157375949386373771958956185848070201
I get the following error:
factorint(z)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    factorint(z)
  File "C:\Users\user\AppData\Local\Programs\Python\Python37\lib\site-packages\sympy\ntheory\factor_.py", line 1214, in factorint
    n, found_trial = _trial(factors, n, ps, verbose)
  File "C:\Users\user\AppData\Local\Programs\Python\Python37\lib\site-packages\sympy\ntheory\factor_.py", line 705, in _trial
    for d in candidates:
  File "C:\Users\user\AppData\Local\Programs\Python\Python37\lib\site-packages\sympy\ntheory\generate.py", line 163, in primerange
    self.extend(b)
  File "C:\Users\user\AppData\Local\Programs\Python\Python37\lib\site-packages\sympy\ntheory\generate.py", line 105, in extend
    newsieve = _arange(begin, n + 1)
  File "C:\Users\user\AppData\Local\Programs\Python\Python37\lib\site-packages\sympy\ntheory\generate.py", line 27, in _arange
    return _array('l', range(a, b))
OverflowError: Python int too large to convert to C long
