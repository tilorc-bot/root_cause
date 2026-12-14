# 20038: Berkowitz determinant does not use multiple cores sometimes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20038](https://github.com/sympy/sympy/issues/20038) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-09-03 |
| **Updated** | 2020-10-27 |

## Body

Hi,

I am trying to symbolically compute the determinant of a 50x50 matrix using the Berkowitz method on a multi-core machine. It parallelizes on one of the machines I tried but does not use all the cores on another machine I tried. 

## Machine 1:

I submitted my job to one of the nodes of HPC cluster, it parallelized and used all available cores. Using multiple cores lead to a speedup in the computation of the determinant of a smaller matrix of size 16x16. 

## Machine 2:

When I run it on a workstation with 24 cores, it only uses one core and is very slow. I would like to make use of all available cores to speed up this computation. 

## Questions:

1. How can I make sympy use all available cores for the Berkowitz determinant evaluation?
2. Is there any way to parallelize this across multiple nodes using MPI?
3. Is there a faster method of evaluating a symbolic determinant of a matrix as large as 50x50?

## Machine 1 details:

- `uname -a` 

```Linux <machine_name> 3.10.0-1127.18.2.el7.x86_64 #1 SMP Sun Jul 26 15:27:06 UTC 2020 x86_64 x86_64 x86_64 GNU/Linux```

- Python version 3.8.5

- Sympy version 1.6.1

- All installed packages:

```
# Name                    Version                   Build  Channel
_libgcc_mutex             0.1                 conda_forge    conda-forge
_openmp_mutex             4.5                       1_gnu    conda-forge
argon2-cffi               20.1.0                   pypi_0    pypi
argparse                  1.4.0                    pypi_0    pypi
attrs                     19.3.0                     py_0
backcall                  0.2.0                      py_0
beautifulsoup4            4.9.1                    pypi_0    pypi
bleach                    3.1.5                      py_0
brotlipy                  0.7.0           py38h7b6447c_1000
ca-certificates           2020.6.24                     0
certifi                   2020.6.20                py38_0
cffi                      1.14.1                   pypi_0    pypi
chardet                   3.0.4                 py38_1003
cryptography              2.9.2            py38h1ba5d50_0
cycler                    0.10.0                     py_2    conda-forge
cython                    0.29.21                  pypi_0    pypi
dbus                      1.13.16              hb2f20db_0
decorator                 4.4.2                      py_0
deepdish                  0.3.6                    pypi_0    pypi
defusedxml                0.6.0                    pypi_0    pypi
demjson                   2.2.4                    pypi_0    pypi
entrypoints               0.3                      pypi_0    pypi
expat                     2.2.9                he6710b0_2
fontconfig                2.13.0               h9420a91_0
freetype                  2.10.2               he06d7ca_0    conda-forge
glib                      2.65.0               h3eb4bd4_0
gst-plugins-base          1.14.0               hbbd80ab_1
gstreamer                 1.14.0               hb31296c_0
icu                       58.2                 he6710b0_3
idna                      2.10                       py_0
importlib-metadata        1.7.0                    py38_0
importlib_metadata        1.7.0                         0
ipykernel                 5.3.4            py38h5ca1d4c_0
ipython                   7.17.0                   pypi_0    pypi
ipython-genutils          0.2.0                    pypi_0    pypi
ipython_genutils          0.2.0                    py38_0
ipywidgets                7.5.1                      py_0
jedi                      0.17.2                   pypi_0    pypi
jinja2                    2.11.2                     py_0
joblib                    0.16.0                   pypi_0    pypi
jpeg                      9d                   h516909a_0    conda-forge
json5                     0.9.5                      py_0
jsonschema                3.2.0                    py38_0
jtutils                   0.0.6                    pypi_0    pypi
jupyter                   1.0.0                    py38_7
jupyter_client            6.1.6                      py_0
jupyter_console           6.1.0                      py_0
jupyter_core              4.6.3                    py38_0
jupyterlab                2.1.5                      py_0
jupyterlab_server         1.2.0                      py_0
kiwisolver                1.2.0            py38hbf85e49_0    conda-forge
lcms2                     2.11                 hbd6801e_0    conda-forge
ld_impl_linux-64          2.34                 hc38a660_9    conda-forge
leven                     1.0.4                    pypi_0    pypi
libblas                   3.8.0               17_openblas    conda-forge
libcblas                  3.8.0               17_openblas    conda-forge
libffi                    3.3                  he6710b0_2
libgcc-ng                 9.3.0               h24d8f2e_14    conda-forge
libgfortran-ng            7.5.0               hdf63c60_14    conda-forge
libgomp                   9.3.0               h24d8f2e_14    conda-forge
liblapack                 3.8.0               17_openblas    conda-forge
libopenblas               0.3.10          pthreads_hb3c22a3_4    conda-forge
libpng                    1.6.37               hed695b0_1    conda-forge
libsodium                 1.0.18               h7b6447c_0
libstdcxx-ng              9.3.0               hdf63c60_14    conda-forge
libtiff                   4.1.0                hc7e4089_6    conda-forge
libuuid                   1.0.3                h1bed415_2
libwebp-base              1.1.0                h516909a_3    conda-forge
libxcb                    1.14                 h7b6447c_0
libxml2                   2.9.10               he19cac6_1
lz4-c                     1.9.2                he1b5a44_1    conda-forge
markupsafe                1.1.1            py38h7b6447c_0
matplotlib                3.3.0                         1    conda-forge
matplotlib-base           3.3.0            py38h91b0d89_1    conda-forge
mistune                   0.8.4           py38h7b6447c_1000
mpmath                    1.1.0                    pypi_0    pypi
nbconvert                 5.6.1                    py38_0
nbformat                  5.0.7                      py_0
ncurses                   6.2                  he1b5a44_1    conda-forge
networkx                  2.4                      pypi_0    pypi
nibabel                   3.1.1                    pypi_0    pypi
nitime                    0.8.1                    pypi_0    pypi
nose                      1.3.7                    pypi_0    pypi
notebook                  6.1.1                    pypi_0    pypi
numexpr                   2.7.1                    pypi_0    pypi
numpy                     1.19.1           py38h8854b6b_0    conda-forge
olefile                   0.46                       py_0    conda-forge
openssl                   1.1.1g               h7b6447c_0
packaging                 20.4                       py_0
pandas                    1.1.0            py38h950e882_0    conda-forge
pandoc                    2.10                          0
pandocfilters             1.4.2                    py38_1
parso                     0.7.1                    pypi_0    pypi
pcre                      8.44                 he6710b0_0
pexpect                   4.8.0                    py38_0
pickleshare               0.7.5                 py38_1000
pillow                    7.2.0            py38h9776b28_1    conda-forge
pip                       20.2.1                     py_0    conda-forge
prometheus_client         0.8.0                      py_0
prompt-toolkit            3.0.5                      py_0
prompt_toolkit            3.0.5                         0
ptyprocess                0.6.0                    pypi_0    pypi
pycparser                 2.20                       py_2
pygments                  2.6.1                      py_0
pyopenssl                 19.1.0                     py_1
pyparsing                 2.4.7              pyh9f0ad1d_0    conda-forge
pyqt                      5.9.2            py38h05f1152_4
pyrsistent                0.16.0           py38h7b6447c_0
pysocks                   1.7.1                    py38_0
python                    3.8.5                hcff3b4d_1
python-csv                0.0.11                   pypi_0    pypi
python-dateutil           2.8.1                      py_0    conda-forge
python_abi                3.8                      1_cp38    conda-forge
pytz                      2020.1             pyh9f0ad1d_0    conda-forge
pyzmq                     19.0.2                   pypi_0    pypi
qt                        5.9.7                h5867ecd_1
qtconsole                 4.7.5                      py_0
qtpy                      1.9.0                      py_0
readline                  8.0                  he28a2e2_2    conda-forge
requests                  2.24.0                     py_0
scikit-learn              0.23.2                   pypi_0    pypi
scipy                     1.5.2            py38h8c5af15_0    conda-forge
send2trash                1.5.0                    pypi_0    pypi
setuptools                49.2.1           py38h32f6830_0    conda-forge
sip                       4.19.13          py38he6710b0_0
six                       1.15.0             pyh9f0ad1d_0    conda-forge
sklearn                   0.0                      pypi_0    pypi
soupsieve                 2.0.1                    pypi_0    pypi
sqlite                    3.32.3               hcee41ef_1    conda-forge
sympy                     1.6.1                    py38_0    anaconda
tables                    3.6.1                    pypi_0    pypi
tbcontrol                 0.2.1                    pypi_0    pypi
terminado                 0.8.3                    pypi_0    pypi
testpath                  0.4.4                      py_0
threadpoolctl             2.1.0                    pypi_0    pypi
tk                        8.6.10               hed695b0_0    conda-forge
tornado                   6.0.4            py38h1e0a361_1    conda-forge
tqdm                      4.30.0                   pypi_0    pypi
traitlets                 4.3.3                    py38_0
urllib3                   1.25.10                  pypi_0    pypi
wcwidth                   0.2.5                      py_0
webencodings              0.5.1                    pypi_0    pypi
wheel                     0.34.2                     py_1    conda-forge
widgetsnbextension        3.5.1                    py38_0
xlrd                      1.2.0                    pypi_0    pypi
xmltodict                 0.12.0                   pypi_0    pypi
xz                        5.2.5                h516909a_1    conda-forge
zeromq                    4.3.2                he6710b0_2
zipp                      3.1.0                      py_0
zlib                      1.2.11            h516909a_1006    conda-forge
zstd                      1.4.5                h6597ccf_2    conda-forge 
```

## Machine 2 details:

- `uname -a` 

```Linux <machine_name> 4.15.0-101-generic #102~16.04.1-Ubuntu SMP Mon May 11 11:38:16 UTC 2020 x86_64 x86_64 x86_64 GNU/Linux```

- Python version 3.8.5

- Sympy version 1.6.2

- All installed packages:

```
# Name                    Version                   Build  Channel
_libgcc_mutex             0.1                 conda_forge    conda-forge
_openmp_mutex             4.5                       1_gnu    conda-forge
argon2-cffi               20.1.0                   pypi_0    pypi
argparse                  1.4.0                    pypi_0    pypi
attrs                     20.1.0                   pypi_0    pypi
backcall                  0.2.0                    pypi_0    pypi
beautifulsoup4            4.9.1                    pypi_0    pypi
bleach                    3.1.5                    pypi_0    pypi
ca-certificates           2020.6.20            hecda079_0    conda-forge
certifi                   2020.6.20        py38h32f6830_0    conda-forge
cffi                      1.14.2                   pypi_0    pypi
chardet                   3.0.4                    pypi_0    pypi
cycler                    0.10.0                     py_2    conda-forge
cython                    0.29.21                  pypi_0    pypi
decorator                 4.4.2                    pypi_0    pypi
deepdish                  0.3.6                    pypi_0    pypi
defusedxml                0.6.0                    pypi_0    pypi
demjson                   2.2.4                    pypi_0    pypi
entrypoints               0.3                      pypi_0    pypi
fastcache                 1.1.0            py38h1e0a361_1    conda-forge
freetype                  2.10.2               he06d7ca_0    conda-forge
gmp                       6.2.0                he1b5a44_2    conda-forge
gmpy2                     2.1.0b1          py38h04dde30_0    conda-forge
idna                      2.10                     pypi_0    pypi
ipykernel                 5.3.4                    pypi_0    pypi
ipython                   7.18.1                   pypi_0    pypi
ipython-genutils          0.2.0                    pypi_0    pypi
ipywidgets                7.5.1                    pypi_0    pypi
jedi                      0.17.2                   pypi_0    pypi
jinja2                    2.11.2                   pypi_0    pypi
joblib                    0.16.0                   pypi_0    pypi
jpeg                      9d                   h516909a_0    conda-forge
jsonschema                3.2.0                    pypi_0    pypi
jtutils                   0.0.8                    pypi_0    pypi
jupyter                   1.0.0                    pypi_0    pypi
jupyter-client            6.1.7                    pypi_0    pypi
jupyter-console           6.2.0                    pypi_0    pypi
jupyter-core              4.6.3                    pypi_0    pypi
kiwisolver                1.2.0            py38hbf85e49_0    conda-forge
lcms2                     2.11                 hbd6801e_0    conda-forge
ld_impl_linux-64          2.34                 hc38a660_9    conda-forge
leven                     1.0.4                    pypi_0    pypi
libblas                   3.8.0               17_openblas    conda-forge
libcblas                  3.8.0               17_openblas    conda-forge
libffi                    3.2.1             he1b5a44_1007    conda-forge
libgcc-ng                 9.3.0               h24d8f2e_16    conda-forge
libgfortran-ng            7.5.0               hdf63c60_16    conda-forge
libgomp                   9.3.0               h24d8f2e_16    conda-forge
liblapack                 3.8.0               17_openblas    conda-forge
libopenblas               0.3.10          pthreads_hb3c22a3_4    conda-forge
libpng                    1.6.37               hed695b0_2    conda-forge
libstdcxx-ng              9.3.0               hdf63c60_16    conda-forge
libtiff                   4.1.0                hc7e4089_6    conda-forge
libwebp-base              1.1.0                h516909a_3    conda-forge
lz4-c                     1.9.2                he1b5a44_3    conda-forge
markupsafe                1.1.1                    pypi_0    pypi
matplotlib                3.3.1                         1    conda-forge
matplotlib-base           3.3.1            py38h91b0d89_1    conda-forge
mistune                   0.8.4                    pypi_0    pypi
mpc                       1.1.0             h04dde30_1009    conda-forge
mpfr                      4.0.2                he80fd80_1    conda-forge
mpmath                    1.1.0                      py_0    conda-forge
nbconvert                 5.6.1                    pypi_0    pypi
nbformat                  5.0.7                    pypi_0    pypi
ncurses                   6.2                  he1b5a44_1    conda-forge
networkx                  2.5                      pypi_0    pypi
nibabel                   3.1.1                    pypi_0    pypi
nitime                    0.8.1                    pypi_0    pypi
nose                      1.3.7                    pypi_0    pypi
notebook                  6.1.3                    pypi_0    pypi
numexpr                   2.7.1                    pypi_0    pypi
numpy                     1.19.1           py38hbc27379_2    conda-forge
olefile                   0.46                       py_0    conda-forge
openssl                   1.1.1g               h516909a_1    conda-forge
packaging                 20.4                     pypi_0    pypi
pandas                    1.1.1            py38h950e882_0    conda-forge
pandocfilters             1.4.2                    pypi_0    pypi
parso                     0.7.1                    pypi_0    pypi
pexpect                   4.8.0                    pypi_0    pypi
pickleshare               0.7.5                    pypi_0    pypi
pillow                    7.2.0            py38h9776b28_1    conda-forge
pip                       20.2.2                     py_0    conda-forge
prometheus-client         0.8.0                    pypi_0    pypi
prompt-toolkit            3.0.7                    pypi_0    pypi
ptyprocess                0.6.0                    pypi_0    pypi
pycparser                 2.20                     pypi_0    pypi
pygments                  2.6.1                    pypi_0    pypi
pyparsing                 2.4.7              pyh9f0ad1d_0    conda-forge
pyrsistent                0.16.0                   pypi_0    pypi
python                    3.8.5           h1103e12_7_cpython    conda-forge
python-csv                0.0.13                   pypi_0    pypi
python-dateutil           2.8.1                      py_0    conda-forge
python_abi                3.8                      1_cp38    conda-forge
pytz                      2020.1             pyh9f0ad1d_0    conda-forge
pyzmq                     19.0.2                   pypi_0    pypi
qtconsole                 4.7.6                    pypi_0    pypi
qtpy                      1.9.0                    pypi_0    pypi
readline                  8.0                  he28a2e2_2    conda-forge
requests                  2.24.0                   pypi_0    pypi
scikit-learn              0.23.2                   pypi_0    pypi
scipy                     1.5.2            py38h8c5af15_0    conda-forge
selenium                  3.141.0                  pypi_0    pypi
send2trash                1.5.0                    pypi_0    pypi
setuptools                49.6.0           py38h32f6830_0    conda-forge
six                       1.15.0             pyh9f0ad1d_0    conda-forge
sklearn                   0.0                      pypi_0    pypi
soupsieve                 2.0.1                    pypi_0    pypi
sqlite                    3.33.0               h4cf870e_0    conda-forge
sympy                     1.6.2            py38h32f6830_0    conda-forge
tables                    3.6.1                    pypi_0    pypi
tbcontrol                 0.2.1                    pypi_0    pypi
terminado                 0.8.3                    pypi_0    pypi
testpath                  0.4.4                    pypi_0    pypi
threadpoolctl             2.1.0                    pypi_0    pypi
tk                        8.6.10               hed695b0_0    conda-forge
tornado                   6.0.4            py38h1e0a361_1    conda-forge
tqdm                      4.30.0                   pypi_0    pypi
traitlets                 5.0.0                    pypi_0    pypi
urllib3                   1.25.10                  pypi_0    pypi
wcwidth                   0.2.5                    pypi_0    pypi
webencodings              0.5.1                    pypi_0    pypi
wheel                     0.35.1             pyh9f0ad1d_0    conda-forge
widgetsnbextension        3.5.1                    pypi_0    pypi
xlrd                      1.2.0                    pypi_0    pypi
xmltodict                 0.12.0                   pypi_0    pypi
xz                        5.2.5                h516909a_1    conda-forge
zlib                      1.2.11            h516909a_1009    conda-forge
zstd                      1.4.5                h6597ccf_2    conda-forge
```
