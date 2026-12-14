# 19246: Module to find Cross Section second moment or other intergrations throughout the Section  using Gauss Quadrature

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19246](https://github.com/sympy/sympy/issues/19246) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2020-05-03 |
| **Updated** | 2020-05-04 |

## Body

As mentioned in the [proposal](https://docs.google.com/document/d/1T2EzaKHyUbKTz90x3JnuDwErATFo1BDKjXUC0M2F1pA/edit?usp=sharing) I want to introduce a generalized module for calculation of cross-section properties which can be utilized in many mechanics problems for performing complex analysis problems the section doesn't have a regular shape. Section properties that can be utilised in many mechanics problems. (Torsion problem mentioned in the proposal).

Evaluation of moment of Inertia of the quarter annulus wrt to any axis :
In the mentioned example problem the second moment is calculated wrt x-axis using 8 Node Element. The entire section is divided into 2 elements(8 node element is chosen as the section is circular). The meshing part of the problem is not automized yet. If the idea is relevant. I would want further work in making the code more generalized in meshing. 

![moment_of_inertia](https://user-images.githubusercontent.com/23446833/80913959-119e7780-8d66-11ea-8b9e-4e05f711fc84.jpg)

Working code for the above example:
![Screenshot from 2020-05-03 17-51-17](https://user-images.githubusercontent.com/23446833/80914053-bae56d80-8d66-11ea-8cb7-ac3e6c2d77d1.png)
`def  shapefunctionsQ8(s,t):

	shape_funcs = 	[-(1-s)*(1-t)*(1+s+t)/4,
					 (1-s**2)*(1-t)/2,
					 -(1+s)*(1-t)*(1-s+t)/4,
					 (1+s)*(1-t**2)/2,
					 -(1+s)*(1-t)*(1-s-t)/4,
					 (1-s**2)*(1+t)/2,
					 -(1-s)*(1+t)*(1+s-t)/4,
					 (1-s)*(1-t**2)/2]

	dhds = 	[ (1-t)*(1+s+t)/4+ - (1-s)*(1-t)/4,
			  (-s)*(1-t),
			 -(1-t)*(1-s+t)/4+(1+s)*(1-t)/4,
			  (1-t**2)/2,
			 -(1-t)*(1-s-t)/4+(1+s)*(1-t)/4,
			  (-s)*(1+t),
			 -(1+t)*(1+s-t)/4-(1-s)*(1+t)/4,
			 -(1-t**2)/2]

	dhdt =  [ (1-s)*(1+s+t)/4 -(1-s)*(1-t)/4,
             -(1-s**2)/2,
              (1+s)*(1-s+t)/4 - (1+s)*(1-t)/4,
             -(t)*(1+s),
              (1+s)*(1-s-t)/4+(1+s)*(1-t)/4,
              (1-s**2)/2,
             -(1-s)*(1+s-t)/4+(1-s)*(1+t)/4,
             -(t)*(1-s)]

	return shape_funcs,dhds,dhdt

def gauss_integration(xcoord,ycoord):
	## using 3 point Gauss Quadrature 
	points = [-0.2/np.sqrt(15),0,0.2/np.sqrt(15)]
	weights = [5/9,8/9,5/9]
	nel = 2 
	nodes = 8
	#xcoord = [40,55,70,64.575,49.49,38.38,28.28,39.9]
	#ycoord = [0,0,0,26.775,49.49,38.38,28.28,15.3]

	I = 0
	for i in range(len(points)):
		for j in range(len(points)):
			if(i== 1 and j == 1):
				continue
			elif(i==0 and j== 0):
				s,t = points[0],points[0]
			elif(i==0 and j== 1):
				s,t = points[1],points[0]
			elif(i==0 and j== 2):
				s,t = points[2],points[0]
			elif(i==1 and j== 2):
				s,t = points[2],points[1]
			elif(i==2 and j== 2):
				s,t = points[2],points[2]
			elif(i==2 and j== 1):
				s,t = points[1],points[2]
			elif(i==2 and j== 0):
				s,t = points[0],points[2]
			elif(i==1 and j== 0):
				s,t = points[0],points[1]

			shape_funcs,dhds,dhdt = shapefunctionsQ8(s,t)
			jacobian = np.zeros((2,2))
			#print(np.shape(dhds))
			#print(np.shape(dhdt))

			for k  in range(8):

				jacobian[0][0] += dhds[k]*xcoord[k]
				jacobian[0][1] += dhds[k]*ycoord[k]
				jacobian[1][0] += dhdt[k]+xcoord[k]
				jacobian[1][1] += dhdt[k]+ycoord[k]
			detj = np.linalg.det(jacobian)
			fxy = 0
			for k in range(8):
				fxy += shape_funcs[k]*ycoord[k]
			fxy = fxy**2

			for k in range(8):
				I += fxy*shape_funcs[k]*detj*weights[i]*weights[j]
	return I


def quater_annulus():

	### coordinates of nodes of each element 
	xcoord = [[40,55,70,64.575,49.49,38.38,28.28,39.9],
			  [49.49,38.38,28.28,26.78,0,0,0,15.30]]
	ycoord = [[0,0,0,26.775,49.49,38.38,28.28,15.3],
			  [49.49,38.38,28.28,64.67,70,40,55,36.95]]
	res = 0 
	for i in range(len(xcoord)):
		res += gauss_integration(xcoord[i],ycoord[i])
	return res

print("Moment of inertia about x-axis  of quater_annulus : %f mm^2"%quater_annulus())`
