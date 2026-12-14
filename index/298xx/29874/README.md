# 29874: [Discussion] Found some Important research for improving heuristic gcd calculation [polys].

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29874](https://github.com/sympy/sympy/issues/29874) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-13 |
| **Updated** | 2026-08-11 |

## Body

Hi everyone,

I am a beginner contributing to open source for the first time. I have been analyzing the heuristic GCD algorithm (`heuristicgcd.py`) to see if we can optimize how the evaluation point \(x\) is selected. 

Currently, \(x\) is chosen dynamically based on the max norm and trailing/leading coefficients:

```python
f_norm = f.max_norm()
g_norm = g.max_norm()

B = domain(2 * min(f_norm, g_norm) + 29)

x = max(
    min(B, 99 * domain.sqrt(B)),
    2 * min(f_norm // abs(f.LC), g_norm // abs(g.LC)) + 4
)
```

### Phase 1: Data Collection & Insights
To understand the baseline, I randomly generated over 100,000 polynomial pairs with constraints `max_degree = 30` and `max_coefficient = 100,000`. I discarded data points where the actual minimum \(x\) required for a correct result (`min_x`) exceeded 30.

Here are the key insights from my data visualization:

#### 1. Maximum Coefficient vs. `min_x`
<img width="867" height="523" alt="Max Coefficient vs min_x" src="https://github.com/user-attachments/assets/de2de629-2e62-4806-89f5-2d7b41fbacea" />

* **Observation:** Larger maximum coefficients increase the probability of needing a higher value for \(x\).
* **Insight:** The average `min_x` remains remarkably low across the dataset. This suggests that very few polynomial pairs actually require a high evaluation bound.

#### 2. Sign Balance vs. `min_x`
<img width="870" height="515" alt="Sign Balance vs min_x" src="https://github.com/user-attachments/assets/defc5f2e-d21d-4740-8e1c-b3afe6561363" />

* **Observation:** When the number of positive and negative coefficients approaches equality (ratios around 0.0, 0.5, and 1.0), `min_x` spikes dramatically. This can likely be explained by the constructive and destructive nature of polynomial evaluation.
* **Insight:** For polynomial pairs with large coefficients combined with a sign balance ratio close to 0.5, we might want to bypass the heuristic model entirely and fall back to another method.

---

### Phase 2: Testing & Benchmarking
I customized the core code to anchor \(x\) to fixed values and benchmarked them using 10,000 polynomial pairs (`max_degree = 30`, `max_coefficient = 100,000`).

| Fixed Evaluation Point | Accuracy (Match Rate) | Avg Compute Time (vs. Original SymPy) | Speedup |
| :--- | :--- | :--- | :--- |
| **x = 3** | 59.44% | 0.566 ms (vs 0.569 ms) | 1.01x |
| **x = 5** | 76.11% | 0.336 ms (vs 0.360 ms) | 1.07x |
| **x = 25** | 95.13% | 0.174 ms (vs 0.195 ms) | 1.12x |
| **x = 50** | 97.61% | 0.157 ms (vs 0.178 ms) | 1.13x |
| **x = 100** | 98.86% | 0.165 ms (vs 0.189 ms) | 1.14x |
| **x = 1000** | 99.85% | 0.179 ms (vs 0.201 ms) | 1.12x |

While testing these fixed thresholds, the univariate tests passed, but the multivariate tests failed. To address this, I introduced a **tier-based \(x\) determination scheme** which successfully passed all existing internal tests.

#### Initial vs. Custom Tier Benchmarks:
```text
=== ORIGINAL SYMPY ===
WORKLOAD 1 (Moderate Scale): Avg 0.26733 ms per call
WORKLOAD 2 (Heavy 90-Digit): Avg 0.95882 ms per call

=== MY MODIFIED CODE ===
WORKLOAD 1 (Moderate Scale): Avg 0.11824 ms per call
WORKLOAD 2 (Heavy 90-Digit): Avg 0.55155 ms per call
```
**The Dilemma:** While the initial run showed performance boosts, subsequent randomized benchmark comparisons fluctuated—sometimes my tier method was faster, other times the original implementation performed better.

To achieve more consistent performance, I adjusted the tiered ranges based on the size of the maximum coefficient:
* `max_coeff < 10^10` \(\rightarrow x = 1,000\)
* `max_coeff < 10^20` \(\rightarrow x = 100,000\)

This approach yielded highly stable results:
* **Custom Tiers Total Time:** ~0.08 to 0.16 seconds
* **Standard Scaling Total Time:** ~0.83 to 0.92 seconds

---

### Phase 3: Workflow Integration
To leverage the sign-balance insight, I believe a preprocessing step should occur before the inner GCD function is invoked. Looking through the codebase, `_gcd` looks like the primary entry point:

```python
def _gcd(self, other: PolyElement[Er]) -> tuple[PolyElement[Er], PolyElement[Er], PolyElement[Er]]:
    ring = self.ring

    if ring.domain.is_QQ:
        return self._gcd_QQ(other)
    elif ring.domain.is_ZZ:
        return self._gcd_ZZ(other)
    else:  # TODO: don't use dense representation (port PRS algorithms)
        return ring.dmp_inner_gcd(self, other)
```

### Questions for Maintainers
1. **Scope of Optimization:** Is there a viable architectural scope for changing how $x$ is selected here? Do you think implementing a structured, tier-based evaluation point selection will provide a reliable optimization for SymPy's performance?
2. **Polynomial Data Generator:** It appears SymPy doesn't have an internal polynomial data generator specifically tailored for analyzing core GCD algorithms under variable constraints. I have built a custom data generator for this analysis—would the community find value in adding this tool to the testing suite?

