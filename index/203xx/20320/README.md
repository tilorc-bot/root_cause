# 20320: Why use rever for the release script?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20320](https://github.com/sympy/sympy/issues/20320) |
| **State** | open |
| **Labels** | `Releasing` |
| **Opened** | 2020-10-22 |
| **Updated** | 2020-10-25 |

## Body

The release script has just failed with:
```
$ ./release.sh 1.7 1.7rc1
...
activity-error:build_docs:activity failed with execption:
Traceback (most recent call last):
  File "/opt/conda/lib/python3.6/site-packages/rever/activity.xsh", line 83, in __call__
    self.func(*args, **kwargs)
  File "rever.xsh", line 121, in build_docs
  File "/opt/conda/lib/python3.6/site-packages/xonsh/__amalgam__.py", line 22304, in subproc_captured_hiddenobject
    return run_subproc(cmds, captured="hiddenobject")
  File "/opt/conda/lib/python3.6/site-packages/xonsh/__amalgam__.py", line 22267, in run_subproc
    command.end()
  File "/opt/conda/lib/python3.6/site-packages/xonsh/__amalgam__.py", line 15593, in end
    self._end(tee_output=tee_output)
  File "/opt/conda/lib/python3.6/site-packages/xonsh/__amalgam__.py", line 15612, in _end
    self._raise_subproc_error()
  File "/opt/conda/lib/python3.6/site-packages/xonsh/__amalgam__.py", line 15738, in _raise_subproc_error
    raise subprocess.CalledProcessError(rtn, spec.args, output=self.output)
subprocess.CalledProcessError: Command '['cp', 'sympy-1.7.rc1.pdf', '../../../dist/sympy-docs-pdf-1.7.rc1.pdf']' returned non-zero exit status 1.
rewinding to 9e7ae9413d0dbb665aaafacff03c3808f165b2db
```
Somewhere the version is being changed from 1.7rc1 to 1.7.rc1. I know this is a small problem and that it should be easy to fix but somehow it seems quite difficult to fix and the problem is basically the fact that we are using rever for the release script which overcomplicates simple things and makes it difficult to debug anything.

Running rever directly I get:
```
$ rever -a build_docs 1.7rc1
rever.xsh:8:import os
rever.xsh:9:import sys
rever.xsh:10:import unicodedata
rever.xsh:11:from collections import defaultdict, OrderedDict
rever.xsh:12:from collections.abc import Mapping
rever.xsh:13:from getpass import getpass
rever.xsh:14:from contextlib import contextmanager
rever.xsh:15:import json
rever.xsh:16:import glob
rever.xsh:17:import stat
rever.xsh:18:import configparser
rever.xsh:19:import time
rever.xsh:21:import requests
rever.xsh:22:from requests.auth import HTTPBasicAuth
rever.xsh:23:from requests_oauthlib import OAuth2
rever.xsh:25:from rever.activity import activity
rever.xsh:26:from rever.conda import run_in_conda_env
rever.xsh:28:cd ..
Activity '_version' has already been completed!
activity-start:build_docs:starting activity build_docs
The following xontribs are enabled but not installed: 
   xonda
To install them run 
    xpip install xonda
activity-error:build_docs:activity failed with execption:
Traceback (most recent call last):
  File "/Users/enojb/current/sympy/release.sympy.git/37venv/lib/python3.7/site-packages/rever/activity.xsh", line 83, in __call__
    self.func(*args, **kwargs)
  File "rever.xsh", line 100, in build_docs
  File "/Library/Frameworks/Python.framework/Versions/3.7/lib/python3.7/contextlib.py", line 112, in __enter__
    return next(self.gen)
  File "/Users/enojb/current/sympy/release.sympy.git/37venv/lib/python3.7/site-packages/rever/conda.xsh", line 29, in run_in_conda_env
    if env_exists(envname):
  File "/Users/enojb/current/sympy/release.sympy.git/37venv/lib/python3.7/site-packages/rever/conda.xsh", line 8, in env_exists
    envs = json.loads($(conda env list --json))["envs"]
  File "/Users/enojb/current/sympy/release.sympy.git/37venv/lib/python3.7/site-packages/xonsh/built_ins.py", line 977, in subproc_captured_stdout
    return run_subproc(cmds, captured="stdout")
  File "/Users/enojb/current/sympy/release.sympy.git/37venv/lib/python3.7/site-packages/xonsh/built_ins.py", line 961, in run_subproc
    command.end()
  File "/Users/enojb/current/sympy/release.sympy.git/37venv/lib/python3.7/site-packages/xonsh/proc.py", line 2117, in end
    self._end(tee_output=tee_output)
  File "/Users/enojb/current/sympy/release.sympy.git/37venv/lib/python3.7/site-packages/xonsh/proc.py", line 2136, in _end
    self._raise_subproc_error()
  File "/Users/enojb/current/sympy/release.sympy.git/37venv/lib/python3.7/site-packages/xonsh/proc.py", line 2262, in _raise_subproc_error
    raise subprocess.CalledProcessError(rtn, spec.args, output=self.output)
subprocess.CalledProcessError: Command '['conda', 'env', 'list', '--json']' returned non-zero exit status 1.
rewinding to 9e7ae9413d0dbb665aaafacff03c3808f165b2db
```
The command that fails is `conda env list --json` which works fine if I run it directly:
```
$ conda env list --json
{
  "envs": [
    "/Users/enojb/opt/miniconda3",
    "/Users/enojb/opt/miniconda3/envs/test-environment"
  ]
}
```
Over the last few releases I have found that messing around with rever has wasted a lot of time. Using rever makes everything run slowly and makes debugging simple things very tedious. Obviously rever is supposed to be a tool that helps in some way but from my experience so far I don't see any benefit from using it. It would be much simpler, faster, and easier to have a normal Python script that performs the checks and issues the release.

The fact that the release script always pulls from the release branch in github makes for a very slow turnaround time to fix small things. What that means is that it is much better if I can quickly test all of the release steps outside of the release script first, fix everything and then run the release script at the point when it should be expected to work first time. The structure of the rever file makes it difficult to run those steps independently because it insists on running the entire sympy test suite as a dependency. That's why I have moved some code out of the rever.xsh file and into separate .py files that can be run directly.

Really though I don't see what the point is in having anything in the rever.xsh file. I'm tempted to move everything out so that there are just a few plain Python scripts for each step of the release along with a master script that runs them all.

What am I missing here? Presumably rever has some benefits to rever in general but I think that either they don't apply to sympy or we're just not using it in the way that is intended.
