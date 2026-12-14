# 25417: Atomic/natural units

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25417](https://github.com/sympy/sympy/issues/25417) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-24 |
| **Updated** | 2023-07-24 |

## Body

I am trying to do some conversions between `eV`, atomic units, SI, etc. but I find the whole thing confusing:
- in `units.convert_to(..., unit_system=)`, what does the `unit_system` do in these case?
- `natural` unit system is supposed to be the atomic units, but it is missing many [dimensionless numbers and constants](https://en.wikipedia.org/wiki/Hartree_atomic_units). It should include at least `hbar`, `me`, `c`, `elementary_charge`, `bohr_radius`, `Rydberg`, `hartree`, fine_structure`, etc.
- Are the `base_dims` and `base_units` the fundamental dimensions/units that are set to `1`, e.g. in atomic units, the `bohr_radius` is set to `1`, so should it `length` be in `base_dims`? What about complicated constants like `cuolomb_constant`?

Edit: After playing around with this, I find the implementation of the unit system heavily flawed. There does not seem to be any communication between the unit systems, e.g. if you define a variable in an unit_system, you cannot convert between `joules`, `eV`, `Hartree`, etc. without defining the conversion in each unit_system, i.e. in `SI`, `mks`, `cgs_gauss`, `natural` etc.
