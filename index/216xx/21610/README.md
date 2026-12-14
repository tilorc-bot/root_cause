# 21610: Add Boolean operations union, difference for polygons

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21610](https://github.com/sympy/sympy/issues/21610) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2021-06-13 |
| **Updated** | 2021-06-16 |

## Body

After applying boolean operations some edges of two planar polygons are subdivided at the intersection points and touching points. The boundary of the resultant polygon will contain some intersected edges and some whole edges.

The two polygon below are intersecting at points I1 and I2. 
![image](https://user-images.githubusercontent.com/40767716/121818732-94526f80-cca6-11eb-87f3-1ad9e744cca6.png)

Union Operation :
The red polygon will be the resultant polygon after Boolean union (A+B) .
![image](https://user-images.githubusercontent.com/40767716/121818825-31150d00-cca7-11eb-8019-604b67bbe9d9.png)

Difference operation:
The blue polygon will be the resultant polygon after Boolean difference (B-A);
![image](https://user-images.githubusercontent.com/40767716/121818875-8fda8680-cca7-11eb-911e-2c732d3665b5.png)

A way to approach this can be:
The initial points of A are (A1, A2, A3, A4, A5, A6). The initial points of B are (B1, B2, B3, B4, B5). 
First find the intersection points of two polygons and put them in correct orientation according to both the polygons A and B. For the above example intersection points of polygons A and B are I1 and I2. The final points of A will then be (A1, I2, A2, A3, A4, A5, A6, I1). The final points of B will then be (B1, B2, B3, I2, B4, I1, B5). 
Now we have to classify all the edges of polygon A to be whether they are inside the polygon B ,outside polygon B or on the polygon B. And do the same thing for polygon B.

For union operation the edges which lies outside for both the polygons will be the edges of the final polygon.
For difference operation (B-A) the edges of B which lies outside A and the edges of A which lies inside B will be the edges of the final polygon. 
