# 18619: PDF files are generated inside source folder.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18619](https://github.com/sympy/sympy/issues/18619) |
| **State** | open |
| **Labels** | `Documentation`, `physics`, `physics.mechanics`, `vector` |
| **Opened** | 2020-02-09 |
| **Updated** | 2020-02-11 |

## Body

I see people unnoticed this because nobody would read the LaTeX build log

https://api.travis-ci.org/v3/job/648057979/log.txt

But I see Travis detects some junk files 
```
HEAD detached at 928864c6cd
Untracked files:
  (use "git add <file>..." to include in what will be committed)

	doc/src/modules/physics/mechanics/examples/pendulum_nonmin.pdf
	doc/src/modules/physics/mechanics/examples/rollingdisc.pdf
	doc/src/modules/vector/coordsys_rot.pdf

nothing added to commit but untracked files present (use "git add" to track)
```
And when I run `make latex` locally for the build, it's annoying that the pdf files gets generated in the source directory.

Also related to #18632
