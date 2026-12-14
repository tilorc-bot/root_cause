# 24033: int/str conversions broken by latest CPython bugfix releases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24033](https://github.com/sympy/sympy/issues/24033) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2022-09-08 |
| **Updated** | 2022-10-26 |

## Body

Python bugfix releases have just been issued that break converting large integers to and from strings:
```python
>>> import math
>>> n = math.factorial(1559)
>>> n
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: Exceeds the limit (4300) for integer string conversion
```
The limit is set to 4300 decimal digits.

I spotted this after it was reported in Sage which is also affected:
https://trac.sagemath.org/ticket/34506

New releases of CPython 3.10.7, 3.9.14, 3.8.14, 3.7.14 were pushed out with this change yesterday and I think it will also feature in 3.11.0rc3. Note that it is too soon for these to hit SymPy CI yet (there is usually a few days delay before `actions/setup-python` picks them up):
https://mail.python.org/archives/list/python-dev@python.org/message/B25APD6FF27NJWKTEGAFRUDNSVVAFIHQ/

You can see the release note and docs for the change here:
https://docs.python.org/release/3.10.7/whatsnew/3.10.html#notable-security-feature-in-3-10-7
https://docs.python.org/release/3.10.7/library/stdtypes.html#int-max-str-digits

Particular problems about the way that this was done:

1. The change was pushed out in bug fix releases for all supported Python versions within a few days of being committed to there was no time for any downstream CI etc to pick it up.
2. Problems with this change were pointed out in the issue https://github.com/python/cpython/issues/95778 within days of commit but the discussion was just shut down.
3. No alternate API has been provided so there is no function that can be used in place of `str/int` for code that really does want to work with large integers.
4. The limit can be configured by environment variable, by command line, or by setting a global flag in the sys module but *none* of those is appropriate for a **library** like SymPy.
5. This is a significant backwards compatibility break being made in bugfix releases. Apparently the backwards compatibility policy (PEP 387) throws all consideration of mitigation out of the window if something is considered "insecure" and is granted an exception by the steering council.

As for what SymPy is supposed to do honestly I don't know. Nothing seems to have been provided that can even be used as a backwards compatibility shim like:
```python
try:
    from stdlib import old_string_to_int as parse_int
except ImportError:
    parse_int = int
```
Anywhere in the codebase that uses `int(string)` or `str(integer)` is now potentially a bug and no function has been provided that can be used in replacement. Likewise for users if sympy returns an `int` then there's no general way sympy can stop something like `print(num)` from failing.

The CPython issue was shut down but the suggestion was to discuss this at discuss.python.org so I'll do that.
