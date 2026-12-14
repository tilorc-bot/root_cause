# 19056: Introducing torsional analysis module for beam class 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19056](https://github.com/sympy/sympy/issues/19056) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2020-04-02 |
| **Updated** | 2020-04-03 |

## Body

I want to introduce a torsional analysis module in Beam analysis. I have mentioned it in my GSoC proposal also but the issue isn't raised. 
 
 Here is an example implementation of for a torsion problem, I have implemented.

![91268312_206402393981728_8252705257545531392_n](https://user-images.githubusercontent.com/23446833/78274343-b3476480-752d-11ea-9ab8-324e8abeb917.jpg)

````
def torsion():
	##number of elements
	n = 3
	nnodes = 4 
	T = [[150],[-280],[-40],[0]]
	## element length vector
	le = [0.4,0.3,0.5]
	J = 3.771e-7
	G = 80e9
	## global stiffness matrix
	kg = [ [0] * (n+1) for _ in range(n+1)]
	for e in range(n):
		# iterating element wise
		ke = ((J*G)/le[e])*np.array([[1,-1],[-1,1]])
		for i in range(e,e+2):
			for j in range(e,e+2):
				# updating the (i,j)th element if   
				# the global stiffness matrix 
				kg[i][j] = ke[i-e][j-e]	+ kg[i][j]
	kg = np.array(kg)
	kg
	kg_mod = kg[:-1,:-1]
	theta = np.matmul(np.linalg.inv(kg_mod),T[:-1])
	theta = np.append(theta,[[0]],axis=0)
	##after adding the boundary condition
	print('twist values at nodes:')
	print(theta)
	T_node = np.matmul(kg,theta)
	print('the torsion across the body:') 
	e = 0
	tor = []
	temp = 0
	for e in range(n):
		temp =  temp + T_node[e]
		tor.append(temp)
		print(temp)
	print('torsion values at nodes:')
	## print T vs x graph
	lx = []
	tx = []
	for l in arange(0,sum(le),0.001):
		if l < le[0]:
			e = 0
			lx.append(l)
			tx.append(tor[e])
		elif l < le[0]+le[1]:
			e = 1
			lx.append(l)
			tx.append(tor[e])
		elif l < le[0]+le[1]+le[2]:
			e = 2
			lx.append(l)
			tx.append(tor[e])
	plt.plot(lx,tx) # plotting x1, y1 separately 
	plt.title('Torsion plot')
	plt.xlabel("length")
	plt.ylabel("Torsion")
	plt.grid(linestyle='--')
	plt.show()
	return
```
The plot for torional in in member vs length along the element 
![image](https://user-images.githubusercontent.com/23446833/78274723-41234f80-752e-11ea-81e6-ca4ae8ca4699.png)

Please go through if it is fine i will fork this issue and start implementing.
