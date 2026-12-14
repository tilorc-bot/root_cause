# 24953: Test suite fails on `FileNotFoundError`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24953](https://github.com/sympy/sympy/issues/24953) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-03-22 |
| **Updated** | 2023-03-23 |

## Body

Repost from https://github.com/easybuilders/easybuild-easyconfigs/issues/17593

I was getting many errors in sympy's test suite because of failed shutil calls, such as:
```python
__ sympy/codegen/tests/test_algorithms.py:test_newtons_method_function__ccode __
Traceback (most recent call last):
  File "/gpfs/nvme1/1/robertsc/EasyBuild/ebbuildpath/sympy/1.11.1/foss-2022a/sympy-1.11.1/sympy/utilities/_compilation/compilation.py", line 516, in compile_link_import_py_ext
    mod = import_module_from_file(os.path.join(build_dir, extname), sources)
  File "/gpfs/nvme1/1/robertsc/EasyBuild/ebbuildpath/sympy/1.11.1/foss-2022a/sympy-1.11.1/sympy/utilities/_compilation/util.py", line 249, in import_module_from_file
    raise ImportError("Failed to import: '%s'" % filename)
ImportError: Failed to import: '/home/robertsc/eb-workdir/ebtmpdir/eb-omfzk4u0/tmpct97j9ge/_newton'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/robertsc/eb-workdir/easybuild/generic/software/Python/3.10.4-GCCcore-11.3.0/lib/python3.10/shutil.py", line 813, in move
    os.rename(src, real_dst)
FileNotFoundError: [Errno 2] No such file or directory: '/home/robertsc/eb-workdir/ebtmpdir/eb-omfzk4u0/tmpct97j9ge/_newton.c' -> './_newton.c'
```

Fixed by getting the abspath with `readlink -f /home/robertsc/eb-workdir`, which got me `/gpfs/nvme1/1/robertsc/EasyBuild`, and after setting eb's tmpdir to this `abspath / ebtmpdir`, the test suite passed.
