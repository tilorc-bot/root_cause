# 25134: BUG: symbols pickled with sympy 1.8 fail to compare with same symbol generated with sympy 1.12

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25134](https://github.com/sympy/sympy/issues/25134) |
| **State** | open |
| **Labels** | `core`, `regression` |
| **Opened** | 2023-05-12 |
| **Updated** | 2023-05-24 |

## Body

I discovered this change of behaviour in yt's test suite, and was able to reproduce it using unyt only but so far not with pure sympy code.

Reprod in 2 steps (the exact version of unyt doesn't seem to matter much, but for completion, I was able to reprod this with `unyt==2.9.5`)

1. with `sympy==1.8`
```python
import pickle
import unyt as un

u1 = un.Unit("cm")
with open("/tmp/unit.pickle", "wb") as fh:
    pickle.dump(u1, fh)
```

2. with `sympy==1.12`
```python
import pickle
import unyt as un

u1 = un.Unit("cm")
with open("/tmp/unit.pickle", "rb") as fh:
    u2 = pickle.load(fh)
    
assert u2.dimensions == u1.dimensions
```

the assert statement fails.

This is reminiscent of (but not quite identical to) https://github.com/sympy/sympy/issues/22241
Unfortunately this wasn't caught during the pre-release period despite our effort at unyt to exercise this case, because we were only testing that unpickling old objects didn't cause a crash. I've improved the test in unyt to hopefully better cover this in the future: https://github.com/yt-project/unyt/pull/421

I was able to track the regression to the following commit: https://github.com/sympy/sympy/commit/40f0f6cfa2af216247476d3f416c715fefde6335

And I've checked that the following partial revert of it solved the issue
```patch
diff --git a/sympy/core/symbol.py b/sympy/core/symbol.py
index 68c89874c9..9136545c69 100644
--- a/sympy/core/symbol.py
+++ b/sympy/core/symbol.py
@@ -372,7 +372,8 @@ def _eval_refine(self, assumptions):
 
     @property
     def assumptions0(self):
-        return self._assumptions0.copy()
+        return {key: value for key, value
+                in self._assumptions.items() if value is not None}
 
     @cacheit
     def sort_key(self, order=None):
```

Of course I'm not expecting the culprit commit to actually be reverted since it resolved another issue, I'm just reporting every relevant information I could gather.
