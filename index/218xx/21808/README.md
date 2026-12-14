# 21808: TensorIndexHead.set_metric() doesn't do anything

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21808](https://github.com/sympy/sympy/issues/21808) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2021-07-31 |
| **Updated** | 2021-08-02 |

## Body

The `set_metric` method referenced in the documentation of `sympy.tensor.tensor` doesn't appear to do anything.

Here's the method:

```python
    def set_metric(self, tensor):
        self._metric = tensor
```

The `_metric` attribute isn't accessed anywhere in `sympy` as far as I can find. The `metric` property computes the metric based on symmetry and name of the metric only:

```python
    @memoize_property
    def metric(self):
        metric_symmetry = self.args[4]
        metric_name = self.args[5]
        if metric_symmetry is None:
            return None

        if metric_symmetry == 0:
            symmetry = TensorSymmetry.no_symmetry(2)
        elif metric_symmetry == 1:
            symmetry = TensorSymmetry.fully_symmetric(2)
        elif metric_symmetry == -1:
            symmetry = TensorSymmetry.fully_symmetric(-2)

        return TensorHead(metric_name, [self]*2, symmetry)
```

I grepped the repo for any reference to the `_metric` attribute and found nothing.
