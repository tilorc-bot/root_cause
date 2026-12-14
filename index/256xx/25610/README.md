# 25610: Snapshot testing of `simplify`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25610](https://github.com/sympy/sympy/issues/25610) |
| **State** | open |
| **Labels** | `Testing`, `simplify` |
| **Opened** | 2023-08-31 |
| **Updated** | 2023-09-27 |

## Body

I think that there is a controversy about how `simplify` should be tested, 
in the circumstances like

https://github.com/sympy/sympy/pull/25605/files#discussion_r1311918902

Where the fix had made the `simplify` fail some test cases.

I had hold an opinion that the output of simplify, 
should rather be considered invariant by its precise 'literal output',
and you should just write the copy-pasted output of the test, no matter how it simplifies weakly or not, for example,

```python3
In [3]: simplify(p)
Out[3]: 
⎧1      for x < 2    
⎪                    
⎨2  for x ≤ 3 ∧ x > 1
⎪                    
⎩3      otherwise 
```

Any other ideas, like `@xfail`, commenting out, may lead to violating the rules of unit testing, 
or just prioritizes the comfort of development than making tests more conservative,

Notes:

- Although I semantically consider exact-form tests of `simplify` or `integrate` as snapshot tests, people don't grasp the idea as same as I think, and test cases are not distinguished well by something that changes and something that does not. And even for that, I and @oscarbenjamin had conflicting ideas about how to do it properly.

- Writing snapshot tests are often long and verbose. If the expression gets more bigger. In javascript, writing or updating snapshots are automated by some toolings like https://jestjs.io/docs/snapshot-testing. In Python, there is `pytest-snapshot`, but this may be more difficult because we may need to make every SymPy objects (internal use or not) always serializable to `json` or `str`.

- The snapshots can make the diffs bigger, however, this is usually considered a compromise to making the library or app more robust about giving visual regression for users. And although having no test cases like that could have made everyone happier, we couldn't have catched the issue of how `simplify` changed something afterwards.

- I don't think that `hypothesis` may help on this, because I can't get an idea about how invariants of `simplify` looks like. Maybe this is one of the worst examples of how `hypothesis` cannot help.
