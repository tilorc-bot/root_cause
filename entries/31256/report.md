# Wrong coordinates in normal marginals

All six failures come from using original coordinate numbers as positions in successively smaller matrices. After a deletion, every later coordinate moves one position to the left. A second deletion can therefore remove a requested coordinate or address a row beyond the end of the matrix.

## Where the indices diverge

In `sympy/stats/joint_rv_types.py` at `3de2294ddc`, the public `marginal_distribution` converts indexed arguments to component numbers (lines 76–79) and dispatches to the distribution's method (lines 84–85).

```python
    if hasattr(prob_space.distribution, '_marginal_distribution'):
        return prob_space.distribution._marginal_distribution(indices, rv.symbol)
```

`MultivariateNormalDistribution._marginal_distribution` in the same file (lines 184–195) builds the argument list from the requested indices. It then uses the original dimension `k` and original membership test throughout the loop, even as it replaces the mean and covariance matrices.

```python
    def _marginal_distribution(self, indices, sym):
        sym = ImmutableMatrix([Indexed(sym, i) for i in indices])
        _mu, _sigma = self.mu, self.sigma
        k = self.mu.shape[0]
        for i in range(k):
            if i not in indices:
                _mu = _mu.row_del(i)
                _sigma = _sigma.col_del(i)
                _sigma = _sigma.row_del(i)
        return Lambda(tuple(sym), S.One/sqrt((2*pi)**(len(_mu))*det(_sigma))*exp(
            Rational(-1, 2)*(_mu - sym).transpose()*(_sigma.inv()*\
                (_mu - sym)))[0])
```

For a request for index 2 in three dimensions, deleting position 0 leaves original coordinates `[1, 2]`. Deleting position 1 now removes original coordinate 2. The returned function still names its argument `X[2]`, but uses the mean and variance of `X[1]`.

## Evidence from the checks

I ran the unchanged `repro.py` against the clean master tree under Python's `sys.settrace`. I recorded `indices` at entry, `i`, `_mu` and `_sigma` before each deletion at line 190, and the parameters at line 193 or the exception location. All indices below are zero-based.

| Checks | Trace and consequence |
| --- | --- |
| `3D third at zero`, `3D integer index 2 at one standard deviation` | Both calls reached the method with `[2]`. The covariance diagonal went from `[1, 1, 4]` to `[1, 4]` to `[1]`. This gives twice the correct peak and an exponential factor of `exp(-2)` at 2 instead of `exp(-1/2)`. |
| `3D third with distinct means` | The mean went from `[-1, 2, 5]` to `[2, 5]` to `[2]`. The density was centered at 2, distinguishing the second coordinate from both others. |
| `3D first at zero` | The loop deleted position 1, then attempted position 2 on a two-row mean. Line 190 raised `IndexError: Row 2 is out of range.` |
| `3D second at zero` | The first deletion was position 0. The same out-of-range access at position 2 failed on line 190, before either covariance deletion for that iteration. |
| `4D correlated last pair at origin` | Deletions at 0 and 1 left original coordinates `[1, 3]`. The final covariance was `diag(4, 5)`, losing the off-diagonal 2 of the requested pair `[2, 3]`. The determinant was 20 instead of 16, giving `1/(2*pi*sqrt(20))` instead of `1/(8*pi)`. |

I also varied one variance at a time in the reported example. Changing the third variance from 4 to 9 left the returned peak unchanged. Changing only the second variance from 1 to 9 divided it by three, exactly as a tripling of the standard deviation predicts.

The two passing marginal calls (`2D second at zero` and `3D first and third at origin`) each deleted just one position and retained the requested variances. The check `3D joint density integrated at z=0` bypassed this method and gave `1/(2*sqrt(2*pi))`. I did not test singular covariance matrices, symbolic dimensions, or repeated indices.

## Related issues

I found no other issue with evidence of the same deletion error. I searched the mirrored SymPy and mpmath issue titles, bodies and comments for combinations and variants of `marginal`, multivariate or joint normal/Gaussian, `JointRV`, `JointPSpace`, the row error and the issue number. I also searched SymPy issues for vector-valued `Normal` calls, matrix deletion methods and `joint_rv_types.py`.

**#31294 J10** is the closest match. I traced its example with means `[10, 20, 30]` and covariance `diag(1, 2, 3)`. Both requests `(0, 2)` and `(2, 0)` deleted only position 1 and retained means `[10, 30]` and variances `[1, 3]`. Only the argument order changed. Evaluating at the respective means gave a factor of `exp(-800/3)` between the reversed and forward results. I repeated this with `(2, 1, 0)` versus `(0, 1, 2)` and saw the same factor with **no deletions**. J10 pairs reordered arguments with parameters in original order. The six failures here all use increasing indices and require a second deletion.

Other candidates were excluded for the following reasons.

- **#31294 J2 and J9.** I traced J2's one-based `JointRV` example. Index 1 at 1 gave approximately 0.24197 via the generic `JointPSpace.marginal_distribution`, which uses zero-based positions. In J9's random-mean example with `[Z, 0]` and identity covariance, index 0 correctly retained `[Z]` after one deletion. The concern is that the density still depends on the random parameter. J9's other examples and **#15859** concern domain, CDF or `MarginalDistribution.pdf` code.
- **#20540, #20541, #17622 and #31294 J1** concern expectation or sampling of joint variables and indexed expressions. Those operations do not use this normal marginal calculation. The examples in **#20111, #20634 and #21475** use handmade `JointRV` densities or probabilities.
- **#21635, #28818 and #28837** concern full density evaluation or differentiation. I traced the matrix-symbol example from #21635 to `MultivariateNormalDistribution.pdf`. The marginal method appears as adjacent source in its traceback.
- **#14929, #15073, #18625, #21057 and #31294 J8** concern parameter types, names or covariance checks during construction, before any marginal selection. **#28803** concerns recursion in `lambdify` when traversing a joint symbol.
- **#31275 V285 and V286** concern NormalGamma and MultivariateBeta. The former has its own marginal method and the latter uses the generic one. **#19332** discusses integration over random parameters of compound distributions.

I excluded pull requests from the issue list, including #31260, #31262 and #31269, which refer to this report. I did not search separate discussion threads, linked external material or unmirrored review comments. I ran the related examples identified above as traced and assessed the remaining candidates from their text and code paths.
