# 30661: wrong result: `is_isomorphic(FpGroup(F, [a**2]), FpGroup(F, [a**3]))` returns `True`; Expected = `False`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30661](https://github.com/sympy/sympy/issues/30661) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-04 |
| **Updated** | 2026-10-04 |

## Body

sympy commit hash: 9bc95b1a80941bcfe64c1d60e3417fc7bea2562a (current master)
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

```python
In [1]: from sympy.combinatorics.free_groups import free_group

In [2]: from sympy.combinatorics.fp_groups import FpGroup

In [3]: from sympy.combinatorics.homomorphisms import is_isomorphic

In [4]: F, a = free_group("a")

In [5]: G = FpGroup(F, [a**2])

In [6]: H = FpGroup(F, [a**3])

In [7]: is_isomorphic(G, H)
Out[7]: True
```

Expected = False

---

A proper fix might be:

```diff
diff --git a/sympy/combinatorics/homomorphisms.py b/sympy/combinatorics/homomorphisms.py
--- a/sympy/combinatorics/homomorphisms.py
+++ b/sympy/combinatorics/homomorphisms.py
@@ -645,7 +645,7 @@ def group_isomorphism(G, H, isomorphism=True):
         H = simplify_presentation(H)
         # Two infinite FpGroups with the same generators are isomorphic
         # when the relators are same but are ordered differently.
-        if G.generators == H.generators and (G.relators).sort() == (H.relators).sort():
+        if G.generators == H.generators and sorted(G.relators) == sorted(H.relators):
             if not isomorphism:
                 return True
             return (True, homomorphism(G, H, G.generators, H.generators))
 
diff --git a/sympy/combinatorics/tests/test_homomorphisms.py b/sympy/combinatorics/tests/test_homomorphisms.py
--- a/sympy/combinatorics/tests/test_homomorphisms.py
+++ b/sympy/combinatorics/tests/test_homomorphisms.py
@@ -67,6 +67,11 @@ def test_isomorphisms():
 def test_isomorphisms():
 
+    F, a = free_group("a")
+    G = FpGroup(F, [a**2])
+    H = FpGroup(F, [a**3])
+    assert not is_isomorphic(G, H)
+
     F, a, b = free_group("a, b")
     E, c, d = free_group("c, d")
     # Infinite groups with differently ordered relators.
```

---

Feel free to open a PR to fix it :)
