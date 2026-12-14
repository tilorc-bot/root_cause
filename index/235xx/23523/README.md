# 23523: Q: where I can find `sympylive` sphinx extension?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23523](https://github.com/sympy/sympy/issues/23523) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-05-19 |
| **Updated** | 2022-05-20 |

## Body

I'm trying to build `sympy` documentation and I found that it needs `sympylive` module.
Where I can find it? 🤔 
```console
+ /usr/bin/sphinx-build -n -T -b man doc/src build/sphinx/man
Running Sphinx v4.5.0
fatal: not a git repository (or any parent up to mount point /home/tkloczko)
Stopping at filesystem boundary (GIT_DISCOVERY_ACROSS_FILESYSTEM not set).
/home/tkloczko/rpmbuild/BUILD/sympy-sympy-1.10.1/doc/src/conf.py:279: UserWarning: Failed to get the git commit hash as the command 'git rev-parse HEAD' is not working. The commit hash will be assumed as the SymPy master, but the lines may be misleading or nonexistent as it is not the correct branch the doc is built with. Check your installation of 'git' if you want to resolve this warning.
  warnings.warn(
loading translations [en]... done

Traceback (most recent call last):
  File "/usr/lib/python3.8/site-packages/sphinx/registry.py", line 425, in load_extension
    mod = import_module(extname)
  File "/usr/lib64/python3.8/importlib/__init__.py", line 127, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
  File "<frozen importlib._bootstrap>", line 1014, in _gcd_import
  File "<frozen importlib._bootstrap>", line 991, in _find_and_load
  File "<frozen importlib._bootstrap>", line 973, in _find_and_load_unlocked
ModuleNotFoundError: No module named 'sympylive'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/usr/lib/python3.8/site-packages/sphinx/cmd/build.py", line 272, in build_main
    app = Sphinx(args.sourcedir, args.confdir, args.outputdir,
  File "/usr/lib/python3.8/site-packages/sphinx/application.py", line 223, in __init__
    self.setup_extension(extension)
  File "/usr/lib/python3.8/site-packages/sphinx/application.py", line 380, in setup_extension
    self.registry.load_extension(self, extname)
  File "/usr/lib/python3.8/site-packages/sphinx/registry.py", line 428, in load_extension
    raise ExtensionError(__('Could not import extension %s') % extname,
sphinx.errors.ExtensionError: Could not import extension sympylive (exception: No module named 'sympylive')

Extension error:
Could not import extension sympylive (exception: No module named 'sympylive')
```

