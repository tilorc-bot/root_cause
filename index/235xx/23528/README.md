# 23528: 1.10.1: pytest test suite issue

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23528](https://github.com/sympy/sympy/issues/23528) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-05-20 |
| **Updated** | 2022-05-21 |

## Body

I'm trying to package your module as an rpm package. So I'm using the typical PEP517 based build, install and test cycle used on building packages from non-root account.
- `python3 -sBm build -w --no-isolation`
- because I'm calling `build` with `--no-isolation` I'm using during all processes only locally installed modules
- install .whl file in </install/prefix>
- run pytest with PYTHONPATH pointing to sitearch and sitelib inside </install/prefix>

I found that pytest is runnimg forever in `sympy/matrices/tests/test_matrices.py::test_pinv_rank_deficient_when_diagonalization_fails` unit.
Fragment from pytest output:
```console
+ PYTHONPATH=/home/tkloczko/rpmbuild/BUILDROOT/python-sympy-1.10.1-2.fc35.x86_64/usr/lib64/python3.8/site-packages:/home/tkloczko/rpmbuild/BUILDROOT/python-sympy-1.10.1-2.fc35.x86_64/usr/lib/python3.8/site-packages
+ /usr/bin/pytest -ra -v
=========================================================================== test session starts ============================================================================
platform linux -- Python 3.8.13, pytest-7.1.2, pluggy-1.0.0 -- /usr/bin/python3
cachedir: .pytest_cache
rootdir: /home/tkloczko/rpmbuild/BUILD/sympy-sympy-1.10.1, configfile: pytest.ini, testpaths: sympy, doc/src
collected 10797 items

sympy/algebras/tests/test_quaternion.py::test_quaternion_construction PASSED                                                                                         [  0%]
sympy/algebras/tests/test_quaternion.py::test_quaternion_axis_angle PASSED                                                                                           [  0%]
sympy/algebras/tests/test_quaternion.py::test_quaternion_axis_angle_simplification PASSED                                                                            [  0%]
sympy/algebras/tests/test_quaternion.py::test_quaternion_complex_real_addition PASSED                                                                                [  0%]

[..]

sympy/matrices/tests/test_matrices.py::test_simplify_immutable PASSED                                                                                                [ 41%]
sympy/matrices/tests/test_matrices.py::test_replace PASSED                                                                                                           [ 41%]
sympy/matrices/tests/test_matrices.py::test_replace_map PASSED                                                                                                       [ 41%]
sympy/matrices/tests/test_matrices.py::test_atoms PASSED                                                                                                             [ 41%]
sympy/matrices/tests/test_matrices.py::test_pinv PASSED                                                                                                              [ 41%]
sympy/matrices/tests/test_matrices.py::test_pinv_rank_deficient_when_diagonalization_fails
```
ps output
```console
tkloczko 2315283  0.0  0.0 232624 12920 pts/9    Ss   May17   0:10  |               \_ bash -rcfile .bashrc
tkloczko 3518859  0.0  0.0 232760 10916 pts/9    S+   17:49   0:00  |               |   \_ rpmbuild -ba --with check --with failing_tests python-sympy.spec
tkloczko 3537608  0.0  0.0 222960  3436 pts/9    S+   17:50   0:00  |               |       \_ /bin/sh -e /var/tmp/rpm-tmp.BOFkuT
tkloczko 3537609 98.8  0.6 7381196 791044 pts/9  R+   17:50 104:34  |               |           \_ /usr/bin/python3 /usr/bin/pytest -ra -v
tkl
```
Will try to add that unit to --deselect list.
May I ask for some hints to diagnose that issue? 🤔 
