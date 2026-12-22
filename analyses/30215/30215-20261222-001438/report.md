# Cause: `mass_matrix` gives the Lagrange multipliers the opposite sign from `eom`

All three failing checks have one cause. `LagrangesMethod.form_lagranges_equations`
builds the equations of motion with the constraint term `+C.T*λ`, where `C` is
the Jacobian of the constraints. `LagrangesMethod.mass_matrix` returns
`[Md, -C.T]` as the coefficients of the same unknowns `[q'', λ]`. The
right-hand side `forcing` is the same for both, so the `λ` that solves
`mass_matrix*x = forcing` is minus the `λ` in `eom` and `lam_vec`.

## Where

`sympy/physics/mechanics/lagrange.py`, line numbers at commit 3de2294ddc.

`form_lagranges_equations` stores the negated Jacobian, and subtracts the term
made from it:

    286    self.lam_coeffs = linear_eq_to_matrix(-coneqs, qds[:])[0]    # -C
    287    self._term3 = self.lam_coeffs.T * self.lam_vec               # -C.T*λ
    318    self.eom = without_lam - self._term3                         # ... + C.T*λ

The two minus signs cancel in `eom`. The coefficient of `λ` there is therefore
`-lam_coeffs.T`, but `mass_matrix` uses `lam_coeffs.T`, without the second
minus sign:

    347    # TODO : This seems possibly incorrect because lam_coeffs = -C.T.
    348    # [Md -C.T]
    349    return (self._m_d).row_join(self.lam_coeffs.T)

The other two failures follow from line 349:

- `mass_matrix_full` takes its dynamic rows from `mass_matrix` (line 383).
- `MethodBase.rhs` (`method.py`) solves `mass_matrix_full` against
  `forcing_full`. The third check does the same solve.

`forcing` does not make up for the sign. It comes from `without_lam`, which has
no `λ` in it (line 313).

The docstrings contain the same contradiction. The one for `mass_matrix` gives
the equation as `Md*q'' + CT*λ + gd = 0` and then says `[Md -CT]` is returned.

### Why it is easy to miss

- **The accelerations are correct.** Replacing `λ` by `-λ` turns one system into
  the other and leaves `q''` alone.
- **`solve_multipliers()` returns the sign used in `eom`**, although it uses the
  same `mass_matrix`. It solves against the negated right-hand side (line 629):

        sol_list = mass_matrix.LUsolve(-force_matrix)[-k:]

  That negates the whole solution: `λ` comes out with the sign of `eom`, and the
  accelerations, which are discarded, come out negated.
- **The tests pin both signs.** `test_cart_pendulum_lagrange` and
  `test_rolling_disc` assert the present `mass_matrix`. In `test_rolling_disc`
  the assert that compares `mass_matrix` with the coefficients of `eom` is
  commented out, with a note that it fails because of the negative Jacobian.

### History

The mismatch is as old as the class. Commit a054386a48 (August 2012), which
added `LagrangesMethod`, already has `lam_coeffs = -coneqs_mat.jacobian(qd)`,
`eom = term1 - term2 - term3 - term4` and
`_m_d.row_join(lam_coeffs.transpose())`. Commit 3e1eb6aa83 (June 2014) added
`solve_multipliers` with `-force_matrix`. I read these two commits but did not
run them. I ran 1.14.0, and it gives the same values as master.

## How I know

"Docs" is the example in `repro.py`. "Pendulum" is a point mass with
`q1**2 + q2**2 - l**2 = 0`, at rest at the bottom, `(0, -l)`. The table gives
the value of `λ` from each source. Each change was made alone, by patching the
class at run time.

| Code | Example | solving `eom` | `mass_matrix_full` and `rhs()` | `solve_multipliers()` |
|---|---|---|---|---|
| master | docs | 1/2 | **-1/2** | 1/2 |
| master | pendulum | g m/(2l) | **-g m/(2l)** | g m/(2l) |
| 1: sign of the `λ` column in `mass_matrix` flipped | docs | 1/2 | 1/2 | **-1/2** |
| 1: same | pendulum | g m/(2l) | g m/(2l) | **-g m/(2l)** |
| 2: sign of the `λ` term in `eom` flipped | docs | -1/2 | -1/2 | **1/2** |
| 2: same | pendulum | -g m/(2l) | -g m/(2l) | **g m/(2l)** |
| 3: `lam_coeffs` stored as `+C`, its uses unchanged | docs | -1/2 | **1/2** | -1/2 |

Bold marks the value that disagrees with `eom`. The accelerations were correct
in every row.

- **Experiments 1 and 2** each make `mass_matrix` agree with `eom`. So the fault
  is the relative sign of the two, and neither is wrong without the other.
- **Experiment 3** shows that storing the negative Jacobian, which the issue's
  title names, is not itself the cause. With `+C` stored, `eom` and
  `mass_matrix` both flip and still disagree.
- **`solve_multipliers()`** depends on the mismatch: it disagrees with `eom` as
  soon as either side is changed alone.

Further experiments:

- **Size of the error.** On the docs example, `mass_matrix*x - forcing - eom`
  is `[-2*lam1, 2*lam1]`, which is exactly `2*_term3`. Nothing else differs.
- **`repro.py` with line 349 negated in the source.** All six checks pass. Four
  tests in `test_lagrange.py`, `test_lagrange2.py`, `test_linearize.py` and
  `test_system_class.py` then fail: `test_nonminimal_pendulum`,
  `test_rolling_disc`, `test_linearize_pendulum_lagrange_nonminimal` and
  `test_cart_pendulum_lagrange`. They pass on master. They either assert the
  present matrix or use `solve_multipliers()`.
- **Inside `solve_multipliers()`.** On the docs example its system gives
  `[7/4, 7/4, 1/2]` with `-force_matrix` and `[-7/4, -7/4, -1/2]` with
  `+force_matrix`. The true accelerations are `-7/4`.
- **Nonholonomic constraint.** Passing `q1' - q2'` as `nonhol_coneqs` gives the
  same opposite signs.

### A consequence the issue does not mention

`to_linearizer` takes the `λ` term from `_term3`, so it uses the sign of `eom`.
If the `λ` from `rhs()` is put in the operating point of `linearize()`, the
result is wrong. For the pendulum at rest at the bottom, the lower-left entry of
`A` is `-g/l` (stable, correct) with the `λ` from `solve_multipliers()`, and
`+g/l` (unstable) with the `λ` from `rhs()`.

## Not checked

- Which sign convention SymPy should use. The code and docs support both.
- Systems with more than one constraint: I did not compute their multipliers.
  The code treats all columns alike.
- `rhs()` with an `inv_method`, and `System.rhs()` or `JointsMethod` with
  `LagrangesMethod`. From the code, they use the same matrices.
- Code outside SymPy, such as PyDy, that may rely on the present sign.
- The issue's second point, that `mass_matrix` includes the `λ` columns at all.
  Triage took this as documented design, and no check covers it.
- The full test suite. I ran only the four test files named above.

## Related issues

**Same bug:** #31301, item E4 only. That issue is a list of 119 separate
defects, so it is not a duplicate as a whole.

**Considered and rejected:**

- #29825 asks for a common interface for multipliers in `MethodBase`. It is a
  feature request and does not report a wrong sign.
- #31301, item E2 (wrong Lagrange linearization for some coordinate orders) is
  attributed there to `permutation_matrix` in `linearize.py`, which is other
  code.
- #17187 (unexpected linearized pendulum) was a misunderstanding of
  `op_point=None`, as its reporter says.
- #27631 (rolling disc example) is about a tutorial that left out the
  constraints and had the wrong sign of the potential energy.
- #23076 is about gravity passed in `forcelist` in an example.
- #30388 and #21772 are about differing argument and attribute names across the
  method classes.
- #27408 asks what the fourth output of `linearize()` is.
- #11967, #14674, #14243 and #15416 mention `LagrangesMethod`, but by their
  titles concern potential energy input or speed. I did not read them in full.

**How I searched:** I searched the text of all SymPy issues for
`LagrangesMethod`, `hol_coneqs`, `lam_vec`, `lam1`, `solve_multipliers`,
`mass_matrix`, "Lagrange multiplier", "constraint force" and "reaction force".
I judged the remaining hits, mostly about `KanesMethod` or beams, by title only.
In the discussions I looked only at those that mention Lagrange's method. In the
mpmath tracker I searched only for `LagrangesMethod`, with no hits. I did not
search for reports that describe the symptom without any of these words, or for
reports outside the tracker copy.
