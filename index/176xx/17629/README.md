# 17629: parse_latex 'NoneType' object is not callable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17629](https://github.com/sympy/sympy/issues/17629) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2019-09-18 |
| **Updated** | 2023-05-13 |

## Body

Observing this under Python 3.6.9 with Sympy 1.4 and was asked to submit as an issue - have not found a minimal environment that gives rise to this so including the full environment from my current project.

```
>>> from sympy.parsing.latex import parse_latex
>>> parse_latex('x')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "//anaconda3/envs/mumot-env/lib/python3.6/site-packages/sympy/parsing/latex/__init__.py", line 34, in parse_latex
    return _latex.parse_latex(s)
  File "//anaconda3/envs/mumot-env/lib/python3.6/site-packages/sympy/parsing/latex/_parse_latex_antlr.py", line 74, in parse_latex
    lex = LaTeXLexer(stream)
TypeError: 'NoneType' object is not callable
```

Environment (sorry, there's quite a lot of stuff in there:
```
# packages in environment at //anaconda3/envs/mumot-env:
#
# Name                    Version                   Build  Channel
antlr4-python3-runtime    4.5.3                    pypi_0    pypi
appnope                   0.1.0                    pypi_0    pypi
attrs                     19.1.0                     py_0    conda-forge
backcall                  0.1.0                      py_0    conda-forge
bleach                    3.1.0                      py_0    conda-forge
ca-certificates           2019.9.11            hecc5488_0    conda-forge
cairo                     1.14.12              hc4e6be7_4  
certifi                   2016.9.26                py36_0    conda-forge
cycler                    0.10.0                   pypi_0    pypi
decorator                 4.4.0                      py_0    conda-forge
defusedxml                0.6.0                    pypi_0    pypi
entrypoints               0.3                   py36_1000    conda-forge
expat                     2.2.6                h0a44026_0  
fontconfig                2.13.0               h5d5b041_1  
freetype                  2.9.1                hb4e5f40_0  
fribidi                   1.0.5                h1de35cc_0  
gettext                   0.19.8.1             h15daf44_3  
glib                      2.56.2               hd9629dc_0  
graphite2                 1.3.13               h2098e52_0  
graphviz                  2.40.1               hefbbd9a_2  
harfbuzz                  1.8.8                hb8d4a28_0  
icu                       58.2                 h4b95b61_1  
ipykernel                 4.6.1                    pypi_0    pypi
ipython                   7.8.0            py36h5ca1d4c_0    conda-forge
ipython-genutils          0.2.0                    pypi_0    pypi
ipython_genutils          0.2.0                      py_1    conda-forge
ipywidgets                7.5.1                    pypi_0    pypi
jedi                      0.15.1                   py36_0    conda-forge
jinja2                    2.10.1                     py_0    conda-forge
jpeg                      9b                   he5867d9_2  
jsonschema                3.0.2                    py36_0    conda-forge
jupyter-client            5.3.3                    pypi_0    pypi
jupyter-contrib-core      0.3.3                    pypi_0    pypi
jupyter-contrib-nbextensions 0.5.1                    pypi_0    pypi
jupyter-core              4.5.0                    pypi_0    pypi
jupyter-highlight-selected-word 0.2.0                    pypi_0    pypi
jupyter-latex-envs        1.4.6                    pypi_0    pypi
jupyter-nbextensions-configurator 0.4.1                    pypi_0    pypi
jupyter_client            5.3.1                      py_0    conda-forge
jupyter_contrib_core      0.3.3                      py_2    conda-forge
jupyter_core              4.4.0                      py_0    conda-forge
jupyter_nbextensions_configurator 0.4.1                    py36_0    conda-forge
kiwisolver                1.1.0                    pypi_0    pypi
libcxx                    4.0.1                hcfea43d_1  
libcxxabi                 4.0.1                hcfea43d_1  
libedit                   3.1.20181209         hb402a30_0  
libffi                    3.2.1                h475c297_4  
libiconv                  1.15                 hdd342a3_7  
libpng                    1.6.37               ha441bb4_0  
libsodium                 1.0.17               h01d97ff_0    conda-forge
libtiff                   4.0.10               hcb84e12_2  
libxml2                   2.9.9                hf6e021a_1  
lxml                      4.4.1                    pypi_0    pypi
markupsafe                1.1.1            py36h1de35cc_0    conda-forge
matplotlib                3.1.1                    pypi_0    pypi
mistune                   0.8.4           py36h1de35cc_1000    conda-forge
mpmath                    1.1.0                    pypi_0    pypi
mumot                     1.0.0                    pypi_0    pypi
nbconvert                 5.6.0                    py36_1    conda-forge
nbformat                  4.4.0                    pypi_0    pypi
ncurses                   6.1                  h0a44026_1  
networkx                  2.3                      pypi_0    pypi
notebook                  5.4.1                    pypi_0    pypi
numpy                     1.17.2                   pypi_0    pypi
openssl                   1.1.1c               h01d97ff_0    conda-forge
pandoc                    2.7.3                         0    conda-forge
pandocfilters             1.4.2                    pypi_0    pypi
pango                     1.42.4               h060686c_0  
parso                     0.5.1                      py_0    conda-forge
pcre                      8.43                 h0a44026_0  
pexpect                   4.7.0                    py36_0    conda-forge
pickleshare               0.7.5                    pypi_0    pypi
pip                       19.2.2                   py36_0  
pixman                    0.38.0               h1de35cc_0  
prometheus_client         0.7.1                      py_0    conda-forge
prompt_toolkit            2.0.9                      py_0    conda-forge
ptyprocess                0.6.0                   py_1001    conda-forge
pydstool                  0.90.3                   pypi_0    pypi
pygments                  2.4.2                      py_0    conda-forge
pyparsing                 2.4.2                    pypi_0    pypi
pyrsistent                0.15.4           py36h01d97ff_0    conda-forge
python                    3.6.9                h359304d_0  
python-dateutil           2.8.0                      py_0    conda-forge
python-graphviz           0.13                     pypi_0    pypi
pyyaml                    5.1.2                    pypi_0    pypi
pyzmq                     16.0.4                   pypi_0    pypi
readline                  7.0                  h1de35cc_5  
scipy                     1.3.1                    pypi_0    pypi
send2trash                1.5.0                      py_0    conda-forge
setuptools                41.0.1                   py36_0  
six                       1.12.0                   pypi_0    pypi
sqlite                    3.29.0               ha441bb4_0  
sympy                     1.4                      pypi_0    pypi
terminado                 0.8.2                    pypi_0    pypi
testpath                  0.4.2                   py_1001    conda-forge
tk                        8.6.8                ha441bb4_0  
tornado                   4.5.3                    pypi_0    pypi
traitlets                 4.3.2                    pypi_0    pypi
wcwidth                   0.1.7                    pypi_0    pypi
webencodings              0.5.1                    pypi_0    pypi
wheel                     0.33.4                   py36_0  
widgetsnbextension        3.5.1                    pypi_0    pypi
xz                        5.2.4                h1de35cc_4  
yaml                      0.1.7             h1de35cc_1001    conda-forge
zeromq                    4.3.2                h6de7cb9_2    conda-forge
zlib                      1.2.11               h1de35cc_3  
zstd                      1.3.7                h5bba6e5_0  
```
