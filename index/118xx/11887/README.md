# 11887: Can't build RPM

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11887](https://github.com/sympy/sympy/issues/11887) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2016-11-29 |
| **Updated** | 2019-03-13 |

## Body

Hi Folks,

bdist_rpm failed with:

```
# python setup.py bdist_rpm
....
Processing files: sympy-1.0-1.noarch
error: File not found: /tmp/sympy-1.0/build/bdist.linux-x86_64/rpm/BUILDROOT/sympy-1.0-1.x86_64/usr/share/man/man1/isympy.1


RPM build errors:
    File not found: /tmp/sympy-1.0/build/bdist.linux-x86_64/rpm/BUILDROOT/sympy-1.0-1.x86_64/usr/share/man/man1/isympy.1
error: command 'rpmbuild' failed with exit status 1
```
```
# ls -l /tmp/sympy-1.0/build/bdist.linux-x86_64/rpm/BUILDROOT/sympy-1.0-1.x86_64/usr/share/man/man1/
total 4
-rw-r--r-- 1 root root 2834 Mar  8  2016 isympy.1.gz
```


