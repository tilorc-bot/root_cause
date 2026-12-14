# 7981: some radicals that fail to simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7981](https://github.com/sympy/sympy/issues/7981) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2014-09-05 |
| **Updated** | 2021-11-19 |

## Body

These all come from norm tests in `sympy/matrices/tests/test_matrices.py[132]`

For all of them, `Ge()` needs to invoke `.equals(0)` to determine if they are `>=` zero.  These are (almost?) the only tests in the tree that need `.equals(0)` in inequality testing (re: #7838).

Which makes me wonder: perhaps we don't try hard enough to put constants into radicals (or take them out.)

```
     ________________        ______________
    ╱     _____             ╱   _____      
- ╲╱  4⋅╲╱ 221  + 60  + 2⋅╲╱  ╲╱ 221  + 15 

     __________________        ________________
    ╱       _____             ╱     _____      
- ╲╱  - 4⋅╲╱ 221  + 60  + 2⋅╲╱  - ╲╱ 221  + 15 

                                      _____________
      ______________________         ╱      π      
     ╱               π              ╱       ─      
  pi╱   π   ⎛    ___⎞     π      pi╱        2    π 
- ╲╱   2  + ⎝2⋅╲╱ 2 ⎠  + 6   + 2⋅╲╱    1 + 2  + 3  

     __________        _________
  pi╱        π      pi╱  -π     
- ╲╱  1 + 2⋅2   + 2⋅╲╱  2   + 2 

     ______          
  pi╱    π      pi___
- ╲╱  3⋅2   + 2⋅╲╱ 3 

     ______________        _____________
  pi╱  π    π    π      pi╱      π    π 
- ╲╱  2  + 4  + 6   + 2⋅╲╱  1 + 2  + 3  

     __________________        __________________
  pi╱   -π    π      π      pi╱    -π          π 
- ╲╱  50   + 2  + 200   + 2⋅╲╱  100   + 1 + 100  

```

